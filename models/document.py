from datetime import datetime
from annotation import Annotation
class Document:
  def __init__(self, id: str, file_name: str, content: str, path: str, extension: str,
   created_at: datetime, updated_at: datetime,  annotations: list[Annotation] | None = None):
    self.id = id
    self.file_name = file_name
    self.content = content
    self.path = path
    self.extension = extension
    self.created_at = created_at
    self.updated_at = updated_at  
    self.annotations = annotations if annotations is not None else []