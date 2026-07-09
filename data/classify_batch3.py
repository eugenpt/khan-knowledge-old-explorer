#!/usr/bin/env python3
"""Classify batch_3.json exercises by subject based on name analysis."""
import os, json

script_dir = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(script_dir, 'batch_3.json')
with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

result = {}

for item in data:
    slug = item['slug']
    name = item['name']
    
    # SAT prep items have v1- prefix
    if slug.startswith('v1-'):
        result[slug] = 'Test_Prep_SAT'
        continue
    
    # Strip "Test Yourself: " prefix
    topic = name
    if topic.startswith('Test Yourself: '):
        topic = topic[len('Test Yourself: '):]
    
    topic_lower = topic.lower()
    
    # Classify by topic
    if any(kw in topic_lower for kw in [
        'html', 'css', 'js:', 'javascript', 'intro to js', 'html/js', 
        'making webpages', 'drawing & animation', 'programming'
    ]):
        # Also check if it's really computing vs math
        if 'html' in topic_lower or 'css' in topic_lower or 'intro to js' in topic_lower or 'html/js' in topic_lower:
            result[slug] = 'Computing'
        elif 'drawing & animation' in topic_lower or 'intro to js' in topic_lower:
            if slug == 'topic-quiz-exercise-programming':
                result[slug] = 'Computing'
            else:
                result[slug] = 'Computing'
        else:
            result[slug] = 'Computing'
    
    # English Language Arts (grammar, syntax, punctuation, parts of speech)
    elif any(kw in topic_lower for kw in [
        'parts of speech', 'punctuation', 'syntax', 'conventions of standard english',
        'sentences and clauses', 'the modifier', 'the noun', 'the preposition',
        'the pronoun', 'the verb', 'the colon', 'the comma', 'the apostrophe'
    ]):
        result[slug] = 'English_Language_Arts'
    
    # Arts & Humanities (art history periods, art movements, art cultures)
    elif any(kw in topic_lower for kw in [
        'art', 'greek art', 'egyptian art', 'renaissance', 'gothic',
        'romanticism', 'roman', 'victorian', 'arts',
    ]) and slug not in ['topic-quiz-exercise-geometry-angles', 
                         'topic-quiz-exercise-geometry-shapes',
                         'topic-quiz-exercise-geometry-lines',
                         'topic-quiz-exercise-geometry-area-perimeter',
                         'topic-quiz-exercise-geometry-coordinate-plane',
                         'topic-quiz-exercise-geometry-volume-surface-area']:
        # Filter: some geometry items contain angle/shape words but are Math
        if any(kw in topic_lower for kw in ['egyptian art', 'greek art', 'gothic art', 
                                              'renaissance', 'romanticism', 'victorian',
                                              'roman', 'high renaissance']):
            result[slug] = 'Arts_Humanities'
        else:
            # If it's clearly art-related, classify as Arts_Humanities
            if 'art' in topic_lower:
                result[slug] = 'Arts_Humanities'
            else:
                # Default to Math for geometry-related topics
                result[slug] = 'Math'
    
    # History / Social Studies
    elif any(kw in topic_lower for kw in [
        'beginnings', '600 bce', '20th century', 'period 1', 'period 4',
        'period 5', 'period 7', 'period 8', 'postwar era', 'postwar',
        'worlds collide', 'road to revolution', 'rise to world power',
        'early republic', '1491', '1800-1848', '1844-1877', '1890-1945',
        '1945-1980', '1754-1800', 'latin (western) europe', 'europe'
    ]):
        if 'latin' in topic_lower and 'europe' in topic_lower:
            result[slug] = 'History_Social_Studies'
        elif 'beginnings' in topic_lower:
            result[slug] = 'History_Social_Studies'
        else:
            result[slug] = 'History_Social_Studies'
    
    # Science topics
    elif any(kw in topic_lower for kw in [
        'membranes and transport', 'human anatomy', 'structure of a cell',
        'one-dimensional motion', 'physiology', 'cell'
    ]):
        result[slug] = 'Science'
    
    # Math - everything else that's a Test Yourself or matches math keywords
    elif any(kw in topic_lower for kw in [
        'transformaciones', 'valor posicional', 'mensuration', 
        'exponential', 'logarithmic', 'exponents', 'powers', 
        'differential equations', 'addition', 'soustraction', 
        'dérivées', 'derivees', 'dérivation', 'derivation', 'deriv', 'compter', 
        'droites dans le plan', 'expressions littérales', 'expressions litterales',
        'fonctions', 'functions', 'fractions', 'géométrie', 'geometrie', 'intégration', 'integration', 'integral',
        'limites', 'continuité', 'continuite', 'mesure', 'multiplication', 'division',
        'nombres', 'probabilités', 'probabilites', 'probability', 'proportionnalité', 'proportionnalite',
        'puissances', 'propriétés arithmétiques', 'proprietes arithmetiques', 'statistique',
        'suites', 'variable aléatoire', 'variable aleatoire', 'vecteurs', 'volume',
        'arithmetic', 'decimals', 'angles', 'area and perimeter',
        'coordinate plane', 'lines', 'shapes', 'surface area',
        'analytic geometry', 'geometry foundations', 'right triangles',
        'trigonometry', 'trig', 'imaginary', 'complex numbers',
        'number systems', 'quadratic', 'linear inequalities',
        'matrices', 'sequence', 'series', 'vector algebra',
        'indefinite integrals', 'infinite limits', 'riemann sums',
        'conic sections', 'algebra', 'polynomial', 'knowing our numbers',
        'data distributions', 'scatterplots', 'systems of equations',
        'transformations', 'two-variable', 'two-way tables',
        'solid geometry', 'equations', 'inequalities', 'radical',
        'rational', 'negative numbers', 'data management',
        'number sense', 'patterning', 'algebra', 'measurement',
        'arithmetic properties', 'ratios', 'rates', 'proportions',
        'percents', 'units', 'key features of graphs', 'table data',
        'data inferences', 'center, spread', 'volume word problems',
        'right triangle word', 'circle theorem', 'congruence',
        'similarity', 'circle equations', 'one-variable',
        'parts and wholes', 'reading and interpreting data',
        'data handling', 'shape and space', 'visualizing solid shapes',
        'understanding elementary shapes', 'eighth mensuration',
        'puzzles', 'fundamental theorem of calculus',
        'graphs of trigonometric', 'taking derivatives',
        'product, quotient', 'chain rules', 'limits basics',
        'limits from equations', 'limits and continuity',
        'applications of derivatives', 'continuity & differentiability',
        'power series', 'series convergence', 'manipulating functions',
        'introduction to graphs', 'intro to graphs',
        'linear equation', 'linear function', 'linear word',
        'solving linear', 'solving systems', 'interpreting linear',
        'graphing linear', 'quadratic and exponential word',
        'interpreting nonlinear', 'polynomial factors',
        'nonlinear equation', 'function notation', 'isolating quantities',
        'manipulating quadratic', 'radicals and rational exponents',
        'structure in expressions', 'solving quadratic',
        'operations with polynomials', 'radical and rational equations',
        'linear and quadratic systems', 'operations with rational',
        'data collection', 'linear and exponential growth',
        'angles, arc lengths', 'right triangle trig',
        'angles arc lengths', 'équations du premier degré', 'equations du premier degre',
        'inéquations du premier degré', 'inequations du premier degre',
        'unités de numération', 'unites de numération', 'dizaines et centaines',
        'organisation et gestion de données', 'organisation et gestion de donnees',
        'quelques propriétés arithmétiques', 'random variables',
        'ratio and proportion', 'vectors', 'geometry and spatial sense',
        'statistics'
    ]):
        result[slug] = 'Math'
    
    else:
        # Default fallback
        result[slug] = 'Other_Unclear'

# Manual corrections for specific edge cases
# "topic-quiz-exercise-geometrie-dans-l-espace" is geometry (Math), not Science
if 'topic-quiz-exercise-fr-geometrie-dans-l-espace' in result:
    result['topic-quiz-exercise-fr-geometrie-dans-l-espace'] = 'Math'

# "topic-quiz-exercise-shape-space" - Shape and Space is Math (geometry), not Science
if 'topic-quiz-exercise-shape-space' in result:
    result['topic-quiz-exercise-shape-space'] = 'Math'

# "topic-quiz-exercise-one-dimensional-motion" - Physics/Science
if 'topic-quiz-exercise-one-dimensional-motion' in result:
    result['topic-quiz-exercise-one-dimensional-motion'] = 'Science'

# "topic-quiz-exercise-parts-wholes" - "Parts and wholes" is Math (fractions)
if 'topic-quiz-exercise-parts-wholes' in result:
    result['topic-quiz-exercise-parts-wholes'] = 'Math'

# "topic-quiz-exercise-membranes-and-transport" - Biology/Science
if 'topic-quiz-exercise-membranes-and-transport' in result:
    result['topic-quiz-exercise-membranes-and-transport'] = 'Science'

# "topic-quiz-exercise-pre-algebra-math-reasoning" - "Reading and interpreting data" is Math
if 'topic-quiz-exercise-pre-algebra-math-reasoning' in result:
    result['topic-quiz-exercise-pre-algebra-math-reasoning'] = 'Math'

# Verify no hyphens in category names
invalid = {k: v for k, v in result.items() if '-' in v}
if invalid:
    print(f"WARNING: {len(invalid)} entries have hyphens in category names")
    for k, v in invalid.items():
        print(f"  {k}: {v}")

print(f"Total entries classified: {len(result)}")

# Write output file
output_path = os.path.join(script_dir, 'batch_3_subjects.json')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(result, f, indent=2, ensure_ascii=False)
print(f"Output written to: {output_path}")

# Verify no hyphens in category names
categories = set(result.values())
print(f"Categories used: {sorted(categories)}")
