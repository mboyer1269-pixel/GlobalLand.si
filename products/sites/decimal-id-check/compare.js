// Fictional IDs / Identifiants fictifs
const ids = ["0", "9007199254740991", "9007199254740992", "9007199254740993", "18446744073709551615"]
const rows = ids.map(id => [id, String(Number(id)), String(BigInt(id))])
console.log(JSON.stringify(rows))
