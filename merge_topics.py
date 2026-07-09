import json

# Load all data
with open('data/topics.json', 'r', encoding='utf-8') as f:
    topics = json.load(f)

with open('graph-data.json', 'r', encoding='utf-8') as f:
    raw = json.load(f)

with open('data/graph/subject-mapping.json', 'r', encoding='utf-8') as f:
    subject_map = json.load(f)

# Build lookups
existing_slugs = {t['slug'] for t in topics}
raw_by_slug = {n['name']: n for n in raw}

# Find new slugs (in raw but not in topics)
new_slugs = sorted(existing_slugs - existing_slugs)  # empty starter
all_raw_slugs = set(raw_by_slug.keys())
new_slugs = sorted(all_raw_slugs - existing_slugs)
print(f'Existing: {len(topics)}')
print(f'New to add: {len(new_slugs)}')
print(f'Total will be: {len(topics) + len(new_slugs)}')

# Maximum existing code
max_code = max(t['code'] for t in topics)
print(f'Current max code: {max_code}')
next_code = max_code + 1

# Build slug -> code mapping (existing)
slug_to_code = {}
for t in topics:
    slug_to_code[t['slug']] = t['code']

# Create new entries
new_entries = []
for i, slug in enumerate(new_slugs):
    n = raw_by_slug[slug]
    code = next_code + i
    slug_to_code[slug] = code  # add to lookup
    new_entries.append({
        'code': code,
        'slug': slug,
        'name': n['display_name'],
        'h': n['h_position'],
        'v': n['v_position'],
        'link': None,
        'prereqs_resolved': [],  # will fill after all codes known
        'depended_by': [],       # will fill after pass
        'dep_count': 0           # will fill after pass
    })

# Build name lookup from raw data
name_from_slug = {}
for n in raw:
    name_from_slug[n['name']] = n['display_name']

# Resolve prereqs for ALL entries (existing + new)
all_entries = topics + new_entries
# Build a quick slug->entry mapping
entry_by_slug = {}
for e in all_entries:
    entry_by_slug[e['slug']] = e

# Resolve prereqs
for e in all_entries:
    n = raw_by_slug.get(e['slug'])
    if n:
        prereq_slugs = n.get('prereqs', [])
        resolved = []
        for ps in prereq_slugs:
            if ps in slug_to_code and ps in name_from_slug:
                resolved.append({
                    'code': slug_to_code[ps],
                    'slug': ps,
                    'name': name_from_slug[ps]
                })
        e['prereqs_resolved'] = resolved

# Compute depended_by and dep_count for all entries
# Initialize empty
for e in all_entries:
    e['depended_by'] = []
    e['dep_count'] = 0

# Build reverse edges
for e in all_entries:
    for prereq in e.get('prereqs_resolved', []):
        prereq_slug = prereq['slug']
        if prereq_slug in entry_by_slug:
            target = entry_by_slug[prereq_slug]
            target['depended_by'].append({
                'code': e['code'],
                'slug': e['slug'],
                'name': e['name']
            })

# Recompute dep_count
for e in all_entries:
    e['dep_count'] = len(e['depended_by'])

# Add subject field to all entries
for e in all_entries:
    e['subject'] = subject_map.get(e['slug'], 'Unclassified')

# Sort by code
all_entries.sort(key=lambda x: x['code'])

# Save
with open('data/topics.json', 'w', encoding='utf-8') as f:
    json.dump(all_entries, f, indent=2, ensure_ascii=False)

print(f'\nSaved data/topics.json with {len(all_entries)} entries')
print(f'Code range: {all_entries[0]["code"]} to {all_entries[-1]["code"]}')

# Verify
from collections import Counter
subj_tally = Counter(e['subject'] for e in all_entries)
print('\nSubject breakdown:')
for cat, count in subj_tally.most_common():
    print(f'  {cat:30s}: {count:4d}')

# Show some new entries
print(f'\nSample new entries:')
for e in new_entries[:5]:
    print(f'  code={e["code"]:5d}  {e["name"]:50s}  subject={e["subject"]}')
