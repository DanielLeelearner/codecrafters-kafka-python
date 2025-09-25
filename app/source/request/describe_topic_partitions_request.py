import struct

class DescribeTopicPartitionsRequest:
    def __init__(self, request: bytes):
        self.correlation_id = request[8:12]
        (
            self.client_id,
            self.topics,
            self.partition_response_limit, 
            self.cursor
        ) = self.__get_client_partition(request[12:])
        
    def __get_client_partition(self, request: bytes):
        topics = []

        # struct.unpack() always return a tuple, and we want to untuple it.
        client_id_length = struct.unpack(">h", request[:2])[0] 
        client_id = request[2 : 2 + client_id_length]

        # consume the buffer 
        remain_request = request[2 + client_id_length + 1:]
        array_length = remain_request[0] - 1

        # consume the buffer 
        remain_request = remain_request[1:]

        while array_length > 0:
            array_length -= 1

            topic_length = remain_request[0] - 1
            topic_name = remain_request[1: 1 + topic_length]
            
            # add the topic name to the topics array
            topics.append(topic_name)
            
            # remove the current topic and the buffer (length 1, topic length n, and buffer 1)
            remain_request = remain_request[1 + topic_length + 1:]

        partition_response_limit, cursor = 0, -1

        # handle the remaining request
        if len(remain_request) == 6:
            partition_response_limit, cursor, _ = struct.unpack(">ibb", remain_request)
        else:
            partition_response_limit,  _ = struct.unpack(">ib", remain_request)

        return client_id, topics, partition_response_limit, cursor

    def get_response(self):
        throttle_time = 0
        error_code = 3
        topic_id = 0
        is_internal = 0
        array_length = 2
        topic_authorized_operations = 0
        buffer = 0
        cursor = -1

        # Assuming self.correlation_id is defined somewhere in your class
        # Assuming self.client_id is a string attribute of your class
        partition_response = struct.pack(">ibibhb{}s16sbbibbb".format(len(self.topics[0])), 
                                         self.correlation_id, 
                                         buffer, 
                                         throttle_time,
                                         array_length,
                                         error_code,
                                         len(self.topics[0]) + 1,
                                         self.topics[0],
                                         topic_id.to_bytes(4, byteorder='big'),
                                         is_internal,
                                         1,
                                         topic_authorized_operations,
                                         buffer,
                                         cursor,
                                         buffer
                                         )
        partition_response = len(partition_response).to_bytes(4, byteorder='big') + partition_response
        return partition_response
