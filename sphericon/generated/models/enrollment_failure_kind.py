from enum import Enum

class EnrollmentFailureKind(str, Enum):
    Timeout = "timeout",
    Blocked_address = "blocked_address",
    Http_status = "http_status",
    Dns = "dns",
    Connection_refused = "connection_refused",
    Connection_reset = "connection_reset",
    Tls = "tls",
    Protocol = "protocol",
    Network = "network",
    Execution = "execution",
    Invalid_body = "invalid_body",

