require('dotenv').config();

const path = require('path');
const { connect } = require('./src/auth');
const { getQueries } = require('./src/queries');
const { queryAndExport, ensureOutputDir } = require('./src/export');

function parseArgs() {
  const args = process.argv.slice(2);
  const objectsFlag = args.indexOf('--objects');
  if (objectsFlag === -1 || !args[objectsFlag + 1]) {
    return 'all';
  }
  const value = args[objectsFlag + 1];
  return value === 'all' ? 'all' : value.split(',');
}

async function main() {
  const objectNames = parseArgs();
  const outputDir = path.resolve(process.env.OUTPUT_DIR || './output');

  ensureOutputDir(outputDir);

  console.log('Connecting to Salesforce...');
  const conn = await connect();

  const queries = getQueries(objectNames);
  if (queries.length === 0) {
    console.error('No valid objects specified.');
    process.exit(1);
  }

  const results = [];
  for (const query of queries) {
    const result = await queryAndExport(conn, query, outputDir);
    results.push(result);
  }

  console.log('\n--- Export Summary ---');
  for (const { label, count, file } of results) {
    const status = file ? `${count} records -> ${file}` : 'no records';
    console.log(`  ${label}: ${status}`);
  }
  console.log('Done.');
}

main().catch((err) => {
  console.error('Export failed:', err.message);
  process.exit(1);
});
