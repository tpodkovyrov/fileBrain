class Annotation:
  def __init__(self, id: str, document_id: str, content: str, created_at: datetime, updated_at: datetime):
    self.id = id
    self.document_id = document_id
    self.content = content
    self.created_at = created_at
    self.updated_at = updated_at