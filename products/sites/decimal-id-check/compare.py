# Fictional IDs / Identifiants fictifs
import json
ids = ['0', '9007199254740991', '9007199254740992', '9007199254740993', '18446744073709551615']
print(json.dumps([[i, str(int(i))] for i in ids]))
