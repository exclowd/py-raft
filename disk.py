
class Disk:
    def __init__(self):
        # sync_content represents data that has been flushed to disk
        # key: page_id, value: Page object
        self.sync_content = []
        # unsync_content represents data that is in memory but not yet flushed to disk
        # key: page_id, value: Page object
        self.unsync_content = {}
        self.file_size = 0

    def read(self, position, size):
        start_page_id = position // Page.PAGE_SIZE
        end_page_id = (position + size - 1) // Page.PAGE_SIZE
        # Get all pages in range
        content = ""
        for page_id in range(start_page_id, end_page_id + 1):
            if page_id in self.unsync_content:
                page = self.unsync_content[page_id]
            else:
                page = self.sync_content[page_id]
            content += page.read(position % Page.PAGE_SIZE, size)
        return content

    def write(self, position, data):
        start_page_id = position // Page.PAGE_SIZE
        end_page_id = (position + len(data) - 1) // Page.PAGE_SIZE
        offset = 0
        for page_id in range(start_page_id, end_page_id + 1):
            if page_id not in self.unsync_content:
                if page_id < len(self.sync_content):
                    page = self.sync_content[page_id]
                else:
                    page = Page(page_id)
                    self.sync_content.append(page)
                self.unsync_content[page_id] = page
            else:
                page = self.unsync_content[page_id]
            write_position = position % Page.PAGE_SIZE if page_id == start_page_id else 0
            write_size = min(len(data) - offset, Page.PAGE_SIZE - write_position)
            page.write(write_position, data[offset:offset + write_size])
            offset += write_size
            position += write_size

    def flush(self):
        for page_id, page in self.unsync_content.items():
            if page_id >= len(self.sync_content):
                self.sync_content.append(page)
            else:
                self.sync_content[page_id] = page
        self.unsync_content.clear()


class File:
    def __init__(self, name):
        self.name = name
        self.disk = Disk()

    def read(self, position, size):
        return self.disk.read(position, size)

    def write(self, position, data):
        self.disk.write(position, data)

