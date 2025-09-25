import struct

from request.describe_topic_partitions_request import DescribeTopicPartitionsRequest
from request.api_version_request import APIVersionRequest

class KafkaResponse:
    def __init__(self, request: bytes):
        self.request = request 
        self.response = None
        self.api_key = self.__get_api_key(request)

        if self.api_key == 18:
            api_version_request = APIVersionRequest(request)
            self.response = api_version_request.get_response()
        elif self.api_key == 75:
            partition_request = DescribeTopicPartitionsRequest(request)
            self.response = partition_request.get_response()
        else:
            self.response = None

    def __get_api_key(self, request: bytes):
        _, api_key = struct.unpack(">ih", request[:6])
        return api_key