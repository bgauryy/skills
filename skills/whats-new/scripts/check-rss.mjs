#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { fileURLToPath } from "node:url";

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_SOURCES = path.resolve(SCRIPT_DIR, "..", "references", "sources.md");

function printUsage() {
  console.log(`Usage:
  node skills/whats-new/scripts/check-rss.mjs [--sources <sources.md>] [--json-out <report.json>] [--timeout-ms <ms>] [--concurrency <n>] [--failures-only]

What it does:
  1. Reads RSS/Atom URLs from fenced blocks under "### RSS Feeds" in sources.md.
  2. Fetches them concurrently.
  3. Checks whether the response looks like a real feed.
  4. Prints a summary and optionally writes a JSON report.
`);
}

function expandUser(filePath) {
  if (!filePath) return filePath;
  if (filePath === "~") return os.homedir();
  if (filePath.startsWith("~/")) return path.join(os.homedir(), filePath.slice(2));
  return filePath;
}

function resolvePath(filePath) {
  return path.resolve(expandUser(filePath));
}

function parseArgs(argv) {
  const args = {
    sources: DEFAULT_SOURCES,
    jsonOut: "",
    timeoutMs: 15000,
    concurrency: 6,
    failuresOnly: false,
    help: false
  };

  for (let index = 0; index < argv.length; index += 1) {
    const arg = argv[index];
    if (arg === "--help" || arg === "-h") {
      args.help = true;
      continue;
    }
    if (arg === "--failures-only") {
      args.failuresOnly = true;
      continue;
    }
    if (arg === "--sources") {
      args.sources = argv[index + 1] || "";
      index += 1;
      continue;
    }
    if (arg === "--json-out") {
      args.jsonOut = argv[index + 1] || "";
      index += 1;
      continue;
    }
    if (arg === "--timeout-ms") {
      args.timeoutMs = Number(argv[index + 1] || 0);
      index += 1;
      continue;
    }
    if (arg === "--concurrency") {
      args.concurrency = Number(argv[index + 1] || 0);
      index += 1;
      continue;
    }

    throw new Error(`Unknown argument: ${arg}`);
  }

  if (!Number.isFinite(args.timeoutMs) || args.timeoutMs <= 0) {
    throw new Error("Expected --timeout-ms to be a positive number.");
  }
  if (!Number.isInteger(args.concurrency) || args.concurrency <= 0) {
    throw new Error("Expected --concurrency to be a positive integer.");
  }

  return args;
}

function parseFeedCatalog(markdown) {
  const lines = markdown.split(/\r?\n/);
  const feeds = [];
  const seen = new Set();
  let currentSection = "Unknown";
  let awaitingFence = false;
  let insideFeedBlock = false;

  function collectUrlFromLine(value) {
    const markdownLinkMatch = value.match(/\((https?:\/\/[^\s)]+)\)/);
    if (markdownLinkMatch) {
      return markdownLinkMatch[1];
    }
    const urlMatch = value.match(/https?:\/\/\S+/);
    return urlMatch ? urlMatch[0].replace(/[),.;]+$/, "") : "";
  }

  lines.forEach((line, index) => {
    const trimmed = line.trim();
    const sectionMatch = line.match(/^##\s+(.+)$/);
    if (sectionMatch) {
      currentSection = sectionMatch[1].trim();
    }

    if (/^### RSS Feeds/.test(trimmed)) {
      awaitingFence = true;
      insideFeedBlock = false;
      return;
    }

    if (awaitingFence && /^```/.test(trimmed)) {
      awaitingFence = false;
      insideFeedBlock = true;
      return;
    }

    if (insideFeedBlock && /^```/.test(trimmed)) {
      insideFeedBlock = false;
      return;
    }

    if (!insideFeedBlock || trimmed.startsWith("#")) {
      return;
    }

    const url = collectUrlFromLine(trimmed);
    if (url) {
      const dedupeKey = `${currentSection}::${url}`;
      if (seen.has(dedupeKey)) {
        return;
      }
      seen.add(dedupeKey);
      feeds.push({
        section: currentSection,
        url,
        line: index + 1
      });
    }
  });

  return feeds;
}

async function readResponseSample(response, maxBytes = 65536) {
  if (!response.body) {
    return "";
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let totalBytes = 0;
  let text = "";

  try {
    while (totalBytes < maxBytes) {
      const { done, value } = await reader.read();
      if (done) {
        break;
      }

      const remaining = maxBytes - totalBytes;
      const chunk = value.byteLength > remaining ? value.subarray(0, remaining) : value;
      totalBytes += chunk.byteLength;
      text += decoder.decode(chunk, { stream: true });

      if (chunk.byteLength < value.byteLength) {
        break;
      }
    }
  } finally {
    try {
      await reader.cancel();
    } catch {
      // Ignore cancellation errors after we have the sample we need.
    }
  }

  text += decoder.decode();
  return text;
}

function stripTags(value) {
  return value.replace(/<[^>]*>/g, " ");
}

function decodeXmlEntities(value) {
  return value
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&amp;/g, "&")
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

function collapseWhitespace(value) {
  return value.replace(/\s+/g, " ").trim();
}

function looksLikeFeed(contentType, sample) {
  if (/(application|text)\/(atom\+xml|rss\+xml|xml)/i.test(contentType)) {
    return true;
  }

  return /<(rss|feed|rdf:rdf)(\s|>)/i.test(sample) || /<(entry|item)(\s|>)/i.test(sample);
}

function extractTitle(sample) {
  const match = sample.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  if (!match) {
    return "";
  }

  return collapseWhitespace(decodeXmlEntities(stripTags(match[1]))).slice(0, 160);
}

async function checkFeed(feed, options) {
  const startedAt = Date.now();

  try {
    const response = await fetch(feed.url, {
      headers: {
        "user-agent": "whats-new-rss-check/1.0",
        accept: "application/atom+xml, application/rss+xml, application/xml, text/xml;q=0.9, */*;q=0.1"
      },
      redirect: "follow",
      signal: AbortSignal.timeout(options.timeoutMs)
    });

    const sample = await readResponseSample(response);
    const contentType = response.headers.get("content-type") || "";
    const validFeed = response.ok && looksLikeFeed(contentType, sample);
    const title = validFeed ? extractTitle(sample) : "";

    return {
      ...feed,
      ok: validFeed,
      status: response.status,
      contentType,
      finalUrl: response.url,
      title,
      reason: validFeed
        ? "ok"
        : response.ok
          ? "Response did not look like RSS/Atom/XML."
          : `HTTP ${response.status}`,
      durationMs: Date.now() - startedAt
    };
  } catch (error) {
    const causeMessage =
      error && typeof error === "object" && error.cause && typeof error.cause.message === "string"
        ? ` (${error.cause.message})`
        : "";

    return {
      ...feed,
      ok: false,
      status: null,
      contentType: "",
      finalUrl: feed.url,
      title: "",
      reason: `${error.name}: ${error.message}${causeMessage}`,
      durationMs: Date.now() - startedAt
    };
  }
}

async function mapWithConcurrency(items, concurrency, worker) {
  const results = new Array(items.length);
  let cursor = 0;

  async function runWorker() {
    while (true) {
      const index = cursor;
      cursor += 1;
      if (index >= items.length) {
        return;
      }

      results[index] = await worker(items[index], index);
    }
  }

  await Promise.all(
    Array.from({ length: Math.min(concurrency, items.length) }, () => runWorker())
  );

  return results;
}

function buildSummary(results) {
  const passed = results.filter((result) => result.ok);
  const failed = results.filter((result) => !result.ok);
  const bySection = new Map();

  for (const result of results) {
    const current = bySection.get(result.section) || { total: 0, passed: 0, failed: 0 };
    current.total += 1;
    current.passed += result.ok ? 1 : 0;
    current.failed += result.ok ? 0 : 1;
    bySection.set(result.section, current);
  }

  return {
    total: results.length,
    passed: passed.length,
    failed: failed.length,
    sections: Array.from(bySection.entries()).map(([section, counts]) => ({
      section,
      ...counts
    }))
  };
}

function formatResult(result) {
  const marker = result.ok ? "PASS" : "FAIL";
  const status = result.status === null ? "ERR" : String(result.status);
  const titlePart = result.title ? ` | ${result.title}` : "";
  return `${marker} [${status}] ${result.section} :: ${result.url}${titlePart}${result.ok ? "" : ` | ${result.reason}`}`;
}

async function maybeWriteJsonReport(filePath, payload) {
  if (!filePath) {
    return;
  }

  const resolved = resolvePath(filePath);
  await fs.mkdir(path.dirname(resolved), { recursive: true });
  await fs.writeFile(resolved, JSON.stringify(payload, null, 2) + "\n", "utf8");
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    printUsage();
    return;
  }

  const sourcesPath = resolvePath(args.sources || DEFAULT_SOURCES);
  const markdown = await fs.readFile(sourcesPath, "utf8");
  const feeds = parseFeedCatalog(markdown);

  if (feeds.length === 0) {
    throw new Error(`No RSS feed URLs found in ${sourcesPath}.`);
  }

  const results = await mapWithConcurrency(feeds, args.concurrency, (feed) =>
    checkFeed(feed, args)
  );
  const summary = buildSummary(results);
  const filteredResults = args.failuresOnly ? results.filter((result) => !result.ok) : results;

  console.log(`Checked ${summary.total} feed URLs from ${sourcesPath}`);
  console.log(`Passed: ${summary.passed} | Failed: ${summary.failed}`);
  for (const section of summary.sections) {
    console.log(`- ${section.section}: ${section.passed}/${section.total} passed`);
  }
  console.log("");
  for (const result of filteredResults) {
    console.log(formatResult(result));
  }

  await maybeWriteJsonReport(args.jsonOut, {
    checkedAt: new Date().toISOString(),
    sourcesPath,
    summary,
    results
  });

  if (summary.failed > 0) {
    process.exitCode = 1;
  }
}

main().catch((error) => {
  console.error(error.message || String(error));
  process.exitCode = 1;
});
