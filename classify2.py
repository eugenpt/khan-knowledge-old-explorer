import json

# Load mapping
with open('data/graph/subject-mapping.json', 'r') as f:
    mapping = json.load(f)

extra_math_kw = [
    "l'hopital", "lhopital", "riemann", "sigma notation", "summation",
    "nets of polyhedra", "nets of 3d", "dilat", "dilate", "reflect",
    "translations", "rotate", "rotation", "transformation", "congruen",
    "similarit", "symmetr", "quadrilateral", "parallelogram", "trapezoid",
    "rhombus", "kite", "polygon", "polyhedr", "prism", "pyramid",
    "cone", "cylinder", "sphere", "circumference", "radius", "diameter",
    "hypotenuse", "midpoint", "distance formula", "distance between",
    "coordinate plane", "absolute value", "scientific notation",
    "unit rate", "rate conversion", "rate problem",
    "expected value", "empirical rule", "standard deviation",
    "variance", "percentile", "quartile", "box plot", "dot plot",
    "scatterplot", "line of best fit", "correlation", "regression",
    "statistical stud", "statistical question", "cluster", "gap", "peak",
    "outlier", "distribution",
    "direct variation", "inverse variation",
    "matrices", "matrix", "determinant", "inverse matrix",
    "completing the square", "difference of squares", "perfect square",
    "factoring", "quadratic", "polynomial", "binomial", "trinomial",
    "monomial", "exponent", "power", "scientific notation",
    "radian", "degree", "trig", "sin", "cos", "tan",
    "unit circle", "sine", "cosine", "tangent", "pythagorean",
    "hyperbola", "parabola", "ellipse", "conic",
    "asymptote", "focus", "foci", "directrix", "eccentricity",
    "continuity", "discontinuity", "removable", "differentiate",
    "derivative", "product rule", "quotient rule", "chain rule",
    "implicit diff", "critical point", "critical number",
    "maxima", "minima", "inflection", "concavity", "concave",
    "related rates", "optimization", "integration",
    "integral", "trapezoidal", "accumulation",
    "net change", "reverse power rule", "u-substitution",
    "nth term test", "comparison test", "convergence", "divergence",
    "interval of convergence", "power series", "taylor", "maclaurin",
    "polar curve", "tangent to polar", "parametric",
    "limit", "rate of change", "instantaneous",
    "expression value", "combining like terms", "distributive property",
    "distribut", "zero product", "scale copy", "scale factor",
    "corresponding side", "dilation", "rotation", "reflection",
    "translation", "rigid transformation", "symmetry", "line of symmetry",
    "numerator", "denominator", "common denominator",
    "divisibility", "divisible", "remainder",
    "ratio", "proportion", "rate", "convert unit", "conversion",
    "metric", "customary", "gallon", "quart", "pint", "cup",
    "ounce", "pound", "inch", "foot", "yard", "mile",
    "gram", "kilogram", "liter", "milliliter", "meter", "centimeter",
    "millimeter", "kilometer", "second", "minute", "hour",
    "telling time", "clock", "elapsed time",
    "place value", "equal sign", "number line",
    "halves", "fourths", "thirds", "eighths",
    "parallel", "perpendicular", "intersecting",
    "acute", "obtuse", "right angle", "straight angle", "reflex angle",
    "complementary", "supplementary", "vertical angle", "adjacent",
    "alternate interior", "alternate exterior", "corresponding",
    "same-side interior", "transversal", "congruent",
    "area", "volume", "surface area", "perimeter",
    "sector", "segment", "central angle", "inscribed angle",
    "tangent line", "secant line", "law of sines", "law of cosines",
    "special right triangle", "30-60-90", "45-45-90",
    "trig ratio", "reference angle", "periodic", "amplitude", "frequency",
    "phase shift", "vertical shift", "sinusoid", "trigonometric",
    "inverse trig", "arcsin", "arccos", "arctan",
    "radical", "square root", "cube root", "nth root",
    "imaginary", "complex number", "real number",
    "irrational", "integer", "whole number", "natural number",
    "negative number", "positive number", "signed number",
    "opposite", "reciprocal", "multiplicative inverse", "additive inverse",
    "absolute", "order of operation",
    "evaluate", "simplify", "expand", "factor", "substitute",
    "solve", "graph", "plot",
    "function", "relation", "mapping", "input", "output",
    "domain", "range", "vertical line test",
    "one-to-one", "onto", "inverse function", "composite function",
    "linear", "cubic", "quartic", "quintic",
    "exponential", "logarithmic", "logarithm", "log",
    "rational function", "radical function", "absolute value function",
    "piecewise", "step function",
    "coefficient", "constant", "variable", "expression",
    "equation", "inequality", "system", "elimination", "substitution",
    "slope", "intercept", "y-intercept", "x-intercept",
    "rate of change", "average rate",
    "vertex", "axis of symmetry", "maximum", "minimum",
    "increasing", "decreasing", "constant", "positive", "negative",
    "end behavior", "leading coefficient", "degree", "zeros", "roots",
    "multiplicity", "factored form", "standard form", "vertex form",
    "intercept form", "discriminant", "complex root",
    "asymptote", "hole", "vertical asymptote", "horizontal asymptote",
    "slant asymptote", "oblique asymptote", "rational",
    "inverse variation", "direct variation", "joint variation",
    "combination", "permutation", "factorial", "counting principle",
    "sample space", "event", "outcome", "tree diagram", "venn",
    "probability", "conditional", "independent", "dependent",
    "mutually exclusive", "overlapping", "complement", "union", "intersection",
    "expected value", "fair", "random", "theoretical", "experimental",
    "statistics", "data", "survey", "census", "sample", "population",
    "parameter", "statistic", "bias", "random sample",
    "observational study", "experiment", "treatment", "control",
    "placebo", "blinding", "double-blind", "confound",
    "mean", "median", "mode", "range", "interquartile",
    "five number summary", "boxplot", "histogram",
    "dotplot", "stemplot", "frequency table",
    "normal distribution", "bell curve", "z-score",
    "68-95-99.7", "central limit theorem",
    "confidence interval", "margin of error", "critical value",
    "hypothesis test", "p-value", "significance",
    "type i error", "type ii error",
    "t-test", "z-test", "chi-square",
    "anova", "least squares",
    "residual", "coefficient of determination", "r-squared",
    "logistic", "transform", "re-expression",
    "lurking variable", "confounding", "extrapolation", "interpolation",
    "influential", "leverage",
    "pre-algebra", "precalculus", "algebra basics",
    "geometry", "trigonometry", "pre-calc", "pre-calculus",
    "multivariable", "differential equation", "linear algebra",
    "discrete math", "number theory", "set theory", "logic",
    "proof", "conjecture", "counterexample", "induction",
    "deduction", "axiom", "postulate", "theorem", "lemma",
    "corollary", "definition", "if-then", "iff", "contrapositive",
    "converse", "inverse", "biconditional", "truth table",
    "quantifier", "implies",
    "relative position", "identify point", "identify quadrilateral",
    "identify line", "identify ray", "identify symmetrical",
    "explore scale", "shift parabolas", "scale reflect parabolas",
    "powers of powers", "powers of products", "powers of ten",
    "over- and under-estimation", "circumference and rotations",
    "find critical points", "tangents to polar",
    "average rate of change", "instantaneous rate of change",
    "corresponding sides", "defining transformations",
    "analyze quadrilaterals", "categorize",
    "cancel zeros", "dividing by zero",
    "signs of sums", "horizontal vertical lines",
    "determine rotations", "determine translations",
    "types of statistical studies", "making decisions with expected",
    "expected value with", "represent linear systems with matrices",
    "transform polygons using matrices",
    "determine inverse matrices", "determine invertible matrices",
    "matrices as transformations", "new operator definitions",
    "classify", "categorize", "sort by",
    "recognize", "identify", "determine",
    "measure", "measuring", "measuring segments",
    "congruent segments", "points lines and planes",
    "converting units", "converting larger units",
    "convert to smaller", "convert units",
    "coterminal", "unit circle"
]

with open('graph-data.json', 'r', encoding='utf-8') as f:
    raw = json.load(f)

reclassified = 0
for n in raw:
    slug = n['name']
    current = mapping.get(slug, 'Unclassified')
    if current in ('Unclassified', None):
        dn = n['display_name'].lower()
        if any(kw in dn for kw in extra_math_kw):
            mapping[slug] = 'Math'
            reclassified += 1

# Also re-classify ones that are clearly math from slug
for n in raw:
    slug = n['name']
    current = mapping.get(slug, 'Unclassified')
    if current in ('Unclassified', None):
        if any(kw in slug for kw in ['math', 'algebra', 'calculus', 'geometry',
                                       'trig', 'arithmetic', 'statistic',
                                       'quadrat', 'polynomial', 'exponent',
                                       'logarithm', 'function', 'equation',
                                       'inequalit', 'derivative', 'integral',
                                       'fraction', 'decimal', 'percent',
                                       'probability', 'matrix', 'vector',
                                       'sequence', 'series', 'pythagorean',
                                       'differentiation', 'integration']):
            mapping[slug] = 'Math'
            reclassified += 1

from collections import Counter
tally = Counter(mapping.values())
total = sum(tally.values())
print('=== AFTER REFINED CLASSIFICATION ===')
for cat, count in tally.most_common():
    print(f'  {cat:30s}: {count:4d} ({count/total*100:5.1f}%)')

remaining = [n for n in raw if mapping.get(n['name'], 'Unclassified') == 'Unclassified']
print(f'\nRemaining Unclassified: {len(remaining)}')
if remaining:
    print("---")
    for n in remaining:
        print(f'  {n["display_name"]:55s} ({n["name"]})')

# Save
with open('data/graph/subject-mapping.json', 'w', encoding='utf-8') as f:
    json.dump(mapping, f, indent=2, ensure_ascii=False)
print(f'\nSaved subject-mapping.json')
