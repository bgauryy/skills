#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

import { build } from "esbuild";
import { minify } from "html-minifier-terser";

const ROOT_DIR = path.dirname(fileURLToPath(import.meta.url));
const SRC_DIR = path.join(ROOT_DIR, "src");
const OUT_DIR = path.join(ROOT_DIR, "scripts");
const ENTRYPOINTS = [
  "build-report.ts",
  "catalog-sources.ts",
  "check-rss.ts",
  "fetch-rss.ts",
  "report-schema.ts",
  "rss-core.ts"
];
const CLI_ENTRYPOINTS = ["build-report.ts", "catalog-sources.ts", "check-rss.ts", "fetch-rss.ts"];

async function bundleEntryPoints(entrypoints, { banner } = {}) {
  if (!entrypoints.length) return;

  await build({
    entryPoints: entrypoints.map((entry) => path.join(SRC_DIR, entry)),
    outdir: OUT_DIR,
    outbase: SRC_DIR,
    bundle: true,
    charset: "utf8",
    format: "esm",
    legalComments: "none",
    minify: true,
    platform: "node",
    target: "node22",
    logLevel: "info",
    outExtension: {
      ".js": ".mjs"
    },
    ...(banner ? { banner: { js: banner } } : {})
  });
}

async function buildTemplate() {
  const templatePath = path.join(SRC_DIR, "report-template.html");
  const outputPath = path.join(OUT_DIR, "report-template.html");
  const templateHtml = await fs.readFile(templatePath, "utf8");
  const minifiedHtml = await minify(templateHtml, {
    collapseBooleanAttributes: true,
    collapseWhitespace: true,
    keepClosingSlash: true,
    minifyCSS: true,
    minifyJS: true,
    removeComments: true,
    removeRedundantAttributes: false,
    sortAttributes: true,
    sortClassName: true
  });
  await fs.writeFile(outputPath, minifiedHtml.trim() + "\n", "utf8");
}

async function main() {
  await fs.rm(OUT_DIR, { recursive: true, force: true });
  await fs.mkdir(OUT_DIR, { recursive: true });
  await bundleEntryPoints(CLI_ENTRYPOINTS, { banner: "#!/usr/bin/env node" });
  await bundleEntryPoints(ENTRYPOINTS.filter((entry) => !CLI_ENTRYPOINTS.includes(entry)));
  await buildTemplate();

  console.log(
    JSON.stringify(
      {
        builtAt: new Date().toISOString(),
        sourceDir: SRC_DIR,
        outputDir: OUT_DIR,
        cliEntrypoints: CLI_ENTRYPOINTS,
        moduleEntrypoints: ENTRYPOINTS.filter((entry) => !CLI_ENTRYPOINTS.includes(entry)),
        template: "report-template.html"
      },
      null,
      2
    )
  );
}

main().catch((error) => {
  console.error(error.message || String(error));
  process.exitCode = 1;
});
