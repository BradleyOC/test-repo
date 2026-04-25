const fs = require('fs');
const path = require('path');
const Papa = require('papaparse');

function flattenRecord(record) {
  const flat = {};
  for (const [key, value] of Object.entries(record)) {
    if (key === 'attributes') continue;
    if (value && typeof value === 'object' && !Array.isArray(value)) {
      for (const [subKey, subValue] of Object.entries(value)) {
        if (subKey === 'attributes') continue;
        flat[`${key}.${subKey}`] = subValue;
      }
    } else {
      flat[key] = value;
    }
  }
  return flat;
}

async function queryAndExport(conn, query, outputDir) {
  const { label, filename, soql } = query;
  console.log(`\nQuerying ${label}...`);

  const records = [];
  await new Promise((resolve, reject) => {
    conn.query(soql)
      .on('record', (record) => records.push(flattenRecord(record)))
      .on('end', resolve)
      .on('error', reject)
      .run({ autoFetch: true, maxFetch: 100000 });
  });

  if (records.length === 0) {
    console.log(`  No records found for ${label}.`);
    return { label, count: 0, file: null };
  }

  const csv = Papa.unparse(records);
  const outputPath = path.join(outputDir, filename);
  fs.writeFileSync(outputPath, csv, 'utf8');

  console.log(`  Exported ${records.length} records -> ${outputPath}`);
  return { label, count: records.length, file: outputPath };
}

function ensureOutputDir(outputDir) {
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }
}

module.exports = { queryAndExport, ensureOutputDir };
