from zlib import crc32

def get_file_hash(path):
    try:
        with open(path, 'rb') as f:
            data = f.read()
            return crc32(data)
    except Exception as e:
        print(e)
        return 0