const { RuntimeClient } = require(process.argv[2])
const [, , , repoId, endpoint] = process.argv
const issues = endpoint === 'issues'
const method = issues ? 'gitlab.listIssues' : 'gitlab.listMRs'
const params = {
  repo: 'id:' + repoId,
  state: 'opened',
  ...(issues ? { limit: 100 } : { perPage: 100 }),
}

async function list() {
  const client = new RuntimeClient()
  const items = []
  const seen = new Set()
  for (let page = 1; page <= 10000; page++) {
    const { ok, result, error } = await client.call(method, { ...params, page })
    if (!ok || !result || result.error) {
      throw new Error(error?.message || result?.error?.message || 'Orca RPC failed')
    }
    const { totalPages } = result
    if (!Array.isArray(result.items) || !Number.isInteger(totalPages) || totalPages < 0) {
      throw new Error('Invalid Orca page')
    }
    for (const { number, url } of result.items) {
      if (!Number.isSafeInteger(number) || number <= 0 || seen.has(number) || typeof url !== 'string') {
        throw new Error('Invalid or repeated Orca item')
      }
      seen.add(number)
      items.push({ number, url })
    }
    if (page >= totalPages) return items
    if (!result.items.length) throw new Error('Missing Orca page')
  }
  throw new Error('Orca page limit exceeded')
}

list().then(items => console.log(JSON.stringify(items))).catch(error => {
  console.error(error.message)
  process.exitCode = 1
})
