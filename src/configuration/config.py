from pathlib import Path



ROOT_DIR=Path(__file__).parent.parent.parent
DATA_DIR=ROOT_DIR/'data'
TEMPLATES_DIR=ROOT_DIR/'templates'

SQL_CONFIG={
    "host":"localhost",
    "user":"root",
    "password":"129031"
}

NEO4j_CONFIG={
    "uri":"neo4j://localhost:7687",
    "auth":("neo4j","Zytqwer1228.")
}

