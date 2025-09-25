import struct


# message_size, api_key, api_version, corr = struct.unpack(">ihhi", request[:6])
'''

error_code = 0 if 0 <= self.api_version <= 4 else 35
self.response = struct.pack(">iihbhhhbhhhbib", 27, self.correlation_id, error_code, 3, 18, 0, 4, 0, 75, 0, 0, 0, 0, 0)

'''
class APIVersionRequest:
    def __init__(self, request: bytes):
        _, _, self.api_version, self.correlation_id = struct.unpack(">ihhi", request[6:12])

    def get_response(self, request: bytes):
        error_code = 0 if 0 <= self.api_version <= 4 else 35
        response = struct.pack(">iihbhhhbhhhbib", 
                    27, 
                    self.correlation_id, 
                    error_code, 
                    3, 
                    18, 
                    0, 
                    4, 
                    0, 
                    75, 
                    0,
                    0, 
                    0, 
                    0, 
                    0
        )

        return response