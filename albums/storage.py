from django.core.files.storage import FileSystemStorage


class NoLockFileSystemStorage(FileSystemStorage):

    def _save(self, name, content):
        content.file.seek(0)
        return super()._save(name, content)