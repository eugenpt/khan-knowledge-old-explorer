import json, re

with open('graph-data.json', 'r', encoding='utf-8') as f:
    raw = json.load(f)

subjects = {}

def add(name, slug):
    subjects.setdefault(name, [])
    subjects[name].append(slug)

for n in raw:
    dn = n['display_name'].lower()
    slug = n['name']
    
    # Quiz / Test Yourself
    if dn.startswith('test yourself'):
        rest = dn[len('test yourself:'):].strip()
        # Determine quiz subject from content keywords
        math_q_words = ['fraction', 'arithmetic', 'algebra', 'geometry', 'calculus', 
                       'statistics', 'probability', 'trig', 'number', 'decimal', 'equation',
                       'function', 'graph', 'derivative', 'integral', 'limit', 'matrix',
                       'vector', 'sequence', 'series', 'multiplic', 'division', 'addition',
                       'subtraction', 'ratio', 'proportion', 'percent', 'exponent',
                       'logarithm', 'quadratic', 'polynomial', 'measurement', 'data handling',
                       'sumando', 'numeros', 'geometri', 'droites', 'probabilidad', 'datos',
                       'eventos', 'derivadas', 'medicion', 'nombres entiers', 'multiplication',
                       'division', 'gestion de donnees', 'organisation']
        science_q_words = ['anatomy', 'physiology', 'biology', 'physics', 'chemistry',
                          'cell', 'organ', 'ecosystem', 'human body', 'earth', 'space',
                          'matter', 'energy']
        humanities_q_words = ['art', 'grammar', 'syntax', 'verb', 'noun', 'sentence',
                            'punctuation', 'writing', 'reading', 'literature', 'victorian',
                            'history', 'war', 'empire', 'revolution', 'civil', 'government',
                            'parts of speech', 'convention']
        if any(w in rest for w in math_q_words):
            add('Quiz (Math)', slug)
        elif any(w in rest for w in science_q_words):
            add('Quiz (Science)', slug)
        elif any(w in rest for w in humanities_q_words):
            add('Quiz (Humanities)', slug)
        else:
            add('Quiz (Other)', slug)
        continue
    
    # /v#-  pattern = SAT / test prep content (SAT sections)
    if re.match(r'^v\d+-', slug):
        # v1 = reading/writing, v2 = math, v3-v4 = math, etc.
        add('Test Prep (SAT)', slug)
        continue

    # Skill checks
    if 'skill-check' in slug or 'skill check' in dn:
        add('Skill Check', slug)
        continue

    # Topic-level quizzes
    if 'topic-quiz' in slug:
        add('Topic Quiz', slug)
        continue
    
    if 'content-check' in slug:
        add('Content Check', slug)
        continue
    
    if 'topic-level-quiz' in slug:
        add('Topic Level Quiz', slug)
        continue
    
    if 'diagnostic' in slug or 'diagnostic' in dn:
        add('Diagnostic', slug)
        continue
    
    # Detect subject from display name keywords
    # (ordered from most specific to general)
    
    # Non-English content
    if any(w in dn for w in ['portugu', 'espanhol', 'français', 'español',
                              'calor, temperatura', 'descarte corret', 'em portugu',
                              'en español', 'en français']):
        # These might be math/science in other languages — check more
        if any(w in dn for w in ['matem', 'númer', 'geometri', 'álgebra', 'estadíst',
                                  'derivad', 'probabilidad', 'sumando', 'restan',
                                  'multiplic', 'divis', 'fraccion', 'decimal',
                                  'medicion', 'datos']):
            add('Math (translated)', slug)
        elif any(w in dn for w in ['biolog', 'físic', 'químic', 'anatom', 'cuerpo',
                                    'célul', 'organ', 'sistema', 'enzym', 'genét',
                                    'evoluc', 'ecosistem', 'energ', 'fuerza',
                                    'movimient', 'ond', 'luz', 'sonid']):
            add('Science (translated)', slug)
        else:
            add('Translated (other)', slug)
        continue

    # Science
    if any(w in dn for w in ['physics', 'chemistry', 'biology', 'metabolism',
            'cell', 'genetics', 'evolution', 'ecosystem', 'optics', 'electro',
            'thermo', 'wave', 'energy', 'force', 'motion', 'kinetic', 'potentia',
            'molecule', 'atom', 'chemical', 'reaction', 'diffusion', 'osmosis',
            'neuron', 'synapse', 'nervous', 'circulatory', 'respiratory',
            'digestive', 'hormone', 'enzyme', 'protein', 'dna', 'rna', 'gene',
            'photosynthesis', 'cellular res', 'mitosis', 'meiosis',
            'contour line', 'seismic', 'earthquake', 'volcano', 'plate tecton',
            'geologic', 'magnetism', 'gravity', 'mass', 'weight', 'density',
            'buoyancy', 'electric', 'circuit', 'battery', 'current', 'voltage',
            'resistance', 'lens', 'mirror', 'refraction', 'reflection',
            'spectrum', 'color', 'sound', 'frequency', 'amplitude',
            'solar system', 'planet', 'orbit', 'star', 'galaxy', 'universe',
            'space', 'astronom', 'geological', 'fossil', 'rock', 'mineral',
            'weather', 'climate', 'atmospher', 'precipit', 'humidity',
            'human anatomy', 'physiology', 'body', 'organ', 'tissue',
            'medicine', 'health', 'nutrition', 'vitamin', 'calorie',
            'immun', 'bacter', 'virus', 'microb', 'parasit', 'fungi',
            'biome', 'biodivers', 'conservation', 'pollution',
            'engineering', 'machine', 'lever', 'pulley', 'gear',
            'computational', 'algorithm', 'binary']):
        add('Science', slug)
        continue
    
    # History / Social Studies
    if any(w in dn for w in ['history', 'civil war', 'empire', 'philosoph',
            'confederation', 'revolution', 'world war', 'cold war',
            'constitution', 'legisla', 'government', 'political',
            'economics', 'supply', 'demand', 'market', 'gdp', 'inflation',
            'fiscal', 'monetary', 'trade', 'scarcity', 'opportunity cost',
            'ppc', 'achaemenid', 'dynast', 'kingdom', 'democracy',
            'republic', 'senate', 'congress', 'president', 'convention',
            'amend', 'bill of rights', 'federal', 'state-building',
            'warring stat', 'daoism', 'legalism', 'confuci', 'buddh',
            'art history', 'renaissance', 'impression', 'baroque',
            'gothic', 'romanes', 'victorian', 'paint', 'sculpt',
            'architect', 'poem', 'poet', 'novel', 'literature',
            'citizen', 'civic', 'election', 'vote', 'political part',
            'supreme court', 'judicial', 'executive', 'legislative',
            'sociolog', 'anthropolog', 'archaeolog', 'geograph',
            'map skill', 'latitude', 'longitude', 'topograph',
            'world religion', 'islm', 'christian', 'judaism', 'hindu',
            'sikh', 'indian state', 'globaliz', 'imperial', 'colon',
            'national', 'independence', 'soviet', 'communism',
            'capitalism', 'socialism', 'industrial', 'agricultur',
            'migration', 'immigr', 'urbaniz', 'demograph',
            'propaganda', 'treaty', 'alliance', 'diplomac']):
        add('History / Social Studies', slug)
        continue
    
    # English / Language Arts
    if any(w in dn for w in ['grammar', 'syntax', 'punctuation', 'verb',
            'noun', 'adjectiv', 'adverb', 'pronoun', 'preposition',
            'conjunction', 'sentence', 'clause', 'phrase', 'subject-verb',
            'tense', 'article', 'parts of speech', 'convention',
            'standard english', 'writing', 'reading', 'vocabulary',
            'affix', 'root', 'prefix', 'suffix', 'synonym', 'antonym',
            'context clue', 'main idea', 'theme', 'character',
            'narrat', 'plot', 'setting', 'summar', 'infer',
            'author', 'purpose', 'tone', 'mood', 'figurative',
            'metaphor', 'simile', 'idiom', 'analogy', 'essay',
            'paragraph', 'topic sentence', 'thesis', 'claim',
            'evidence', 'reason', 'counterclaim', 'rebuttal',
            'argument', 'persuasive', 'informative', 'narrative',
            'latin', 'greek root', 'diction', 'shakespeare',
            'poetry', 'stanza', 'rhyme', 'meter', 'alliteration',
            'fictional', 'nonfiction', 'biography', 'autobiography',
            'memoir', 'myth', 'folktale', 'fable', 'fairytale',
            'genre', 'mystery', 'science fiction', 'fantasy',
            'drama', 'comedy', 'tragedy', 'dialogue', 'monologue',
            'soliloquy', 'stage direction', 'act', 'scene']):
        add('English / Language Arts', slug)
        continue
    
    # Computing / CS
    if any(w in dn for w in ['programming', 'code', 'algorithm', 'html',
            'css', 'javascript', 'python', 'loop', 'variable',
            'array', 'object', 'class', 'method', 'recursion',
            'binary', 'sort', 'search', 'comput', 'software',
            'debug', 'function', 'parameter', 'argument',
            'conditional', 'boolean', 'string', 'integer',
            'float', 'data type', 'exception', 'error',
            'library', 'module', 'import', 'syntax error',
            'logic error', 'runtime error', 'compiler',
            'interpreter', 'terminal', 'command line',
            'database', 'sql', 'query', 'table', 'schema',
            'network', 'protocol', 'http', 'api', 'server',
            'client', 'encryption', 'cyber', 'hack',
            'robot', 'automation', 'ai', 'machine learning',
            'web', 'website', 'app', 'mobile', 'responsive',
            'internet', 'packet', 'ip', 'dns', 'url',
            'pixel', 'code', 'sprite', 'draw', 'animation',
            'hour of code', 'hour of drawing', 'hour of sql']):
        add('Computing', slug)
        continue

    # Math keywords (broad)
    if any(w in dn for w in ['algebra', 'arithmetic', 'geometry', 'trig',
            'calculus', 'statistics', 'probability', 'fraction',
            'decimal', 'percent', 'equation', 'function', 'graph',
            'number', 'angle', 'area', 'volume', 'measure',
            'ratio', 'proportion', 'count', 'add', 'subtract',
            'multiply', 'divide', 'digit', 'place value',
            'shape', 'coordinate', 'quadratic', 'polynomial',
            'exponent', 'logarithm', 'pythagorean', 'circle',
            'triangle', 'slope', 'intercept', 'derivative',
            'integral', 'limit', 'vector', 'matrix', 'sequence',
            'series', 'line plot', 'bar graph', 'picture graph',
            'time', 'length', 'weight', 'mass', 'kilogram',
            'liter', 'milliliter', 'meter', 'centimeter',
            'inch', 'foot', 'yard', 'mile', 'pound', 'ounce',
            'gallon', 'quart', 'pint', 'cup', 'round',
            'estimate', 'pattern', 'money', 'coin', 'dollar',
            'cent', 'word problem', 'logic', 'set', 'proof',
            'theorem', 'axiom', 'domain', 'range', 'intervals',
            'inequalit', 'expressions', 'equivalen', 'measurement',
            'data', 'mean', 'median', 'mode', 'range', 'average',
            'standard dev', 'variance', 'quartile', 'percentile',
            'box plot', 'dot plot', 'histogram', 'scatterplot',
            'correlation', 'regression', 'probability',
            'permutation', 'combination', 'factorial',
            'independent', 'dependent', 'event', 'outcome',
            'sample space', 'tree diagram', 'venn diagram',
            'counting', 'addition rule', 'multiplication rule',
            'binomial', 'normal distribution', 'z-score',
            'sampling', 'bias', 'survey', 'experiment',
            'observational', 'study design', 'random',
            'significant', 'p-value', 'confidence interval',
            'hypothesis', 'null', 'alternative', 't-test',
            'chi-square', 'anova', 'correlation coefficient',
            'foundations', 'skill', 'exercise', 'challenge',
            'making 5', 'making ten', 'groups of ten',
            'tens and ones', 'hundreds', 'equal sign',
            'compare', 'order', 'sort', 'classify',
            'tell time', 'clock', 'calendar', 'schedule',
            'money', 'coin', 'dollar', 'nickel', 'dime',
            'quarter', 'penny', 'make 10', 'make ten',
            'number line', 'greater than', 'less than',
            'equal to', 'compare size']):
        add('Math', slug)
        continue
    
    # If we get here, try one last broad check
    if any(w in dn for w in ['art', 'music', 'dance', 'theatre',
                              'photograph', 'film', 'cinema',
                              'ceramic', 'pottery', 'weav',
                              'fashion', 'design', 'graphic',
                              'typography', 'calligraphy',
                              'mosaic', 'stained glass',
                              'fresco', 'tapestry']):
        add('Arts', slug)
        continue
    
    add('Unclassified', slug)

# Print results
print('=== DERIVED SUBJECT GROUPINGS ===')
total = sum(len(v) for v in subjects.values())
for cat, entries in sorted(subjects.items(), key=lambda x: -len(x[1])):
    pct = len(entries)/total*100
    print(f'  {cat:30s}: {len(entries):4d} ({pct:5.1f}%)')

# Show unclassified
unclassified = subjects.get('Unclassified', [])
if unclassified:
    unclass_nodes = [n for n in raw if n['name'] in unclassified]
    print(f'\n=== Unclassified ({len(unclassified)}) ===')
    for n in unclass_nodes:
        print(f'  {n["display_name"]:55s} ({n["name"]})')

# Save the subject mapping
mapping = {}
for cat, slugs in subjects.items():
    for s in slugs:
        mapping[s] = cat

with open('data/graph/subject-mapping.json', 'w', encoding='utf-8') as f:
    json.dump(mapping, f, indent=2, ensure_ascii=False)
print(f'\nSaved subject-mapping.json ({len(mapping)} entries)')
