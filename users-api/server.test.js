const test = require('node:test')
const assert = require('node:assert/strict')
const server = require('./server')

test('CRUD, validation and request limits', async t => {
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve))
  t.after(() => server.close())
  const url = 'http://127.0.0.1:' + server.address().port + '/users'
  async function request(method, path, status, body) {
    const res = await fetch(url + path, { method, body })
    assert.equal(res.status, status, method + ' ' + path)
    return res.json()
  }
  const user = await request('POST', '', 201, '{"name":"  Тест "}')
  const path = '/' + user.id
  assert.equal(user.name, 'Тест')
  assert.deepEqual(await request('GET', path, 200), user)
  assert.equal((await request('GET', '', 200)).length, 2)
  for (const method of ['PUT', 'PATCH']) {
    const result = await request(method, path, 200, JSON.stringify({name: method}))
    assert.equal(result.name, method)
  }
  await request('DELETE', path, 200)
  await request('GET', path, 404)
  await request('DELETE', '', 405)
  await request('POST', '', 400, '{')
  await request('POST', '', 400, '{"name":" "}')
  await request('POST', '', 413, 'x'.repeat(16385))
})
