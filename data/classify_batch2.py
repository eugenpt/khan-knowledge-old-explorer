#!/usr/bin/env python3
"""Classify exercises in batch_2.json by subject."""
import json

with open(r'C:\EP\Git\khan-academy-map\data\batch_2.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

result = {}

for entry in data:
    slug = entry['slug']
    name = entry['name']
    current = entry['current_subject']
    prereqs = entry['prereqs']
    dependents = entry['dependents']
    name_lower = name.lower()

    # === Handle "Test Yourself" quizzes ===
    if name.startswith('Test Yourself:'):
        topic = name[len('Test Yourself:'):].strip()
        t = topic.lower()

        # Art / Humanities
        if any(kw in t for kw in ['art between the wars', 'realism, impressionism',
                                   'baroque art', 'early renaissance',
                                   'avant-garde']):
            result[slug] = 'Arts_Humanities'
        # History / Social Studies
        elif any(kw in t for kw in ['civil war era', 'ancient near east']):
            result[slug] = 'History_Social_Studies'
        # Science
        elif any(kw in t for kw in ['atoms, compounds, and ions',
                                     'atoms, compounds, and ions',
                                     'atomic structure']):
            result[slug] = 'Science'
        # Computing
        elif any(kw in t for kw in ['algorithm', 'cryptography']):
            result[slug] = 'Computing'
        # Math - everything else is Math
        else:
            result[slug] = 'Math'
        continue

    # === Handle non-quiz entries ===

    # History / Social Studies
    if current == 'History / Social Studies':
        result[slug] = 'History_Social_Studies'
        continue

    # Content Check - mostly history
    if current == 'Content Check':
        result[slug] = 'History_Social_Studies'
        continue

    # Diagnostic - SAT prep
    if current == 'Diagnostic':
        result[slug] = 'Test_Prep_SAT'
        continue

    # Skill Check
    if current == 'Skill Check':
        sc = name_lower
        if 'civil war' in sc or 'postwar' in sc:
            result[slug] = 'History_Social_Studies'
        elif any(kw in sc for kw in ['geometric optics', 'atoms, compounds',
                                      'one-dimensional motion', 'structure of a cell']):
            result[slug] = 'Science'
        else:
            result[slug] = 'Math'
        continue

    # Translated (other)
    if current == 'Translated (other)':
        if any(kw in name_lower for kw in ['calor', 'temperatura', 'temperature']):
            result[slug] = 'Science'
        else:
            result[slug] = 'Other_Unclear'
        continue

    # Science - some are actually calculus applied problems (Math)
    if current == 'Science':
        if any(kw in name_lower for kw in ['motion', 'rate of change', 'planar motion',
                                            'related rates', 'motion along']):
            result[slug] = 'Math'
        elif any(kw in name_lower for kw in ['contour', 'metabolism']):
            result[slug] = 'Science'
        else:
            result[slug] = 'Math'
        continue

    # All remaining entries are Math (functions, algebra, calculus, vectors, matrices, etc.)
    result[slug] = 'Math'

print(json.dumps(result, indent=2, ensure_ascii=False))
