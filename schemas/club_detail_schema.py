club_detail_schema = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "bookTitle": {"type": "string"},
        "bookAuthors": {"type": "string"},
        "publicationYear": {"type": "integer"},
        "created": {"type": "string"},
        "updated": {"type": "string"},
        "users": {"type": "array"}
    },
    "required": ["id", "bookTitle", "bookAuthors", "publicationYear"]
}