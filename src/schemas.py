from enum import StrEnum

from pydantic import BaseModel, HttpUrl, field_validator


class Difficulty(StrEnum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    INSANE = "insane"


class Judge(StrEnum):
    CODEFORCES = "codeforces"
    ATCODER = "atcoder"
    KATTIS = "kattis"
    CSES = "cses"
    USACO = "usaco"
    HACKERRANK = "hackerrank"
    SPOJ = "spoj"
    YOSUPO = "yosupo"
    DMOJ = "dmoj"
    COJ = "coj"
    LEETCODE = "leetcode"


class LectureTag(StrEnum):
    CPP = "c++"
    CONDITIONALS = "if-else"
    LOOPS = "for-while"
    ARRAYS = "arrays"
    STRINGS = "strings"
    SIMULATION = "simulation"
    BRUTE_FORCE = "brute-force"
    COMPLETE_SEARCH = "complete-search"
    SORTING = "sorting"
    STL_ALGORITHMS = "stl-algorithms"
    STL_ASSOCIATIVE = "stl-associative"
    CASEWORK = "casework"
    GREEDY = "greedy"
    GRAPH_STRUCTURE = "graph-structure"
    RECTANGLE_GEOMETRY = "rectangle-geometry"

    PREFIX_SUMS = "prefix-sums"
    TWO_POINTERS = "two-pointers"
    BINARY_SEARCH = "binary-search"
    CUSTOM_COMPARATORS = "custom-comparators"
    DISCRETIZATION = "discretization"
    PRIORITY_QUEUES = "priority-queues"
    GRAPH_TRAVERSAL = "graph-traversal"
    FLOOD_FILL = "flood-fill"
    TREES = "trees"
    FUNCTIONAL_GRAPHS = "functional-graphs"
    BITWISE_OPERATORS = "bitwise-operators"

    DIVISIBILITY = "divisibility"
    MODULAR_ARITHMETIC = "modular-arithmetic"
    COMBINATORICS = "combinatorics"
    DP = "dp"
    DP_KNAPSACK = "dp-knapsack"
    DP_GRIDS = "dp-grids"
    DP_LIS = "dp-lis"
    DP_BITMASK = "dp-bitmask"
    DP_RANGE = "dp-range"
    DP_DIGIT = "dp-digit"
    SSSP = "sssp"
    DISJOINT_SETS = "dsu"
    TOPOSORT = "toposort"
    APSP = "apsp"
    MST = "mst"
    STACKS = "stacks"
    SLIDING_WINDOW = "sliding-window"
    POINT_UPDATE_RANGE_SUM = "point-update-range-sum"
    DP_TREES = "dp-trees"
    EULER_TOUR = "euler-tour"
    SPARSE_TABLE = "sparse-table"
    LCA = "lca"
    TREE_DIAMETER = "tree-diameter"
    UNIMODAL_FUNCTIONS = "unimodal-function"
    HASHING = "hashing"
    HASHMAPS = "hashmaps"
    MEET_IN_THE_MIDDLE = "meet-in-the-middle"

    FENWICK_TREE = "fenwick-tree"
    SEGMENT_TREE = "segment-tree"
    SWEEP_LINE_RANGE_QUERYES = "sweep-line-range-queries"
    RANGE_UPDATE_RANGE_QUERIES = "range-update-range-queries"
    RANGE_QUERIES_2D = "range-queries-2d"
    DIVIDE_AND_CONQUER = "divide-and-conquer"
    SQRT_DECOMPOSITION = "sqrt-decomposition"
    BINARY_LIFTING = "binary-lifting"
    SMALL_TO_LARGE = "small-to-large"
    HL_DECOMPOSITION = "hl-decomposition"
    CENTROID_DECOMPOSITION = "centroid-decomposition"
    VIRTUAL_TREE = "virtual-tree"
    KRUSKAL_RECONSTRUCTION_TREE = "krt"
    INCLUSION_EXCLUSION_PRINCIPLE = "pie"
    MATRIX_EXPONENTIATION = "matrix-exp"
    BITSETS = "bitsets"
    DP_DC = "dp-dc"
    DP_SOS = "dp-sos"

    WAVELET_TREE = "wavelet-tree"
    SEGMENT_TREE_BEATS = "segment-tree-beats"
    PERSISTENCE = "persistence"
    TREAP = "treap"
    ALIENS_TRICK = "aliens-trick"
    SLOPE_TRICK = "slope-trick"

    SIEVE = "sieve"
    BIPARTITE_GRAPH = "bipartite-graph"
    CONSTRUCTIVE = "constructive"
    INTERACTIVE = "interactive"


class Problem(BaseModel):
    name: str
    url: HttpUrl
    judge: Judge
    difficulty: Difficulty
    lectures: list[LectureTag]
    must_solve: bool = False
    comment: str = ""

    @field_validator("lectures", mode="before")
    @classmethod
    def parse_lectures(cls, value):
        if isinstance(value, str):
            return [LectureTag(tag.strip()) for tag in value.split("|") if tag.strip()]
        return value
