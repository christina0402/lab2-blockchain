import csv

chain = []
votes_received = set()
pending_blocks = []

with open('input.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        if row['type'] == 'vote':
            votes_received.add(row['block_id'])
        elif row['type'] == 'block':
            block = {'id': row['block_id'], 'view': int(row['view'])}
            if block['id'] in votes_received and (not chain or block['view'] == chain[-1]['view'] + 1):
                chain.append(block)
            else:
                pending_blocks.append(block)

added = True
while added:
    added = False
    for block in pending_blocks[:]:
        if block['id'] in votes_received and (not chain or block['view'] == chain[-1]['view'] + 1):
            chain.append(block)
            pending_blocks.remove(block)
            added = True

print("Зібраний ланцюг блоків:")
for b in chain:
    print(f"Block ID: {b['id']}, View: {b['view']}")