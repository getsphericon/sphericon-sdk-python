from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ....models.broadcast_review import BroadcastReview
    from ....models.problem_details import ProblemDetails

class ReviewRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /telegram-broadcasts/{broadcastId}/review
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ReviewRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/telegram-broadcasts/{broadcastId}/review{?at}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ReviewRequestBuilderGetQueryParameters]] = None) -> Optional[BroadcastReview]:
        """
        Read what scheduling the broadcast would approve (ADR 0132, ADR 0272): every author of a change to it since it was last scheduled or sent, the revision that was read on, the `recipients` it would take now (absent while no audience is chosen) and every reason Schedule would refuse it in `refusals`, each with the code Schedule refuses with and the field at fault. A broadcast that cannot be sent is still answered with 200; only an unknown broadcast is a 404. Not send-class: over MCP no mcp:send.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[BroadcastReview]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.broadcast_review import BroadcastReview

        return await self.request_adapter.send_async(request_info, BroadcastReview, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ReviewRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Read what scheduling the broadcast would approve (ADR 0132, ADR 0272): every author of a change to it since it was last scheduled or sent, the revision that was read on, the `recipients` it would take now (absent while no audience is chosen) and every reason Schedule would refuse it in `refusals`, each with the code Schedule refuses with and the field at fault. A broadcast that cannot be sent is still answered with 200; only an unknown broadcast is a 404. Not send-class: over MCP no mcp:send.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> ReviewRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ReviewRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ReviewRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class ReviewRequestBuilderGetQueryParameters():
        """
        Read what scheduling the broadcast would approve (ADR 0132, ADR 0272): every author of a change to it since it was last scheduled or sent, the revision that was read on, the `recipients` it would take now (absent while no audience is chosen) and every reason Schedule would refuse it in `refusals`, each with the code Schedule refuses with and the field at fault. A broadcast that cannot be sent is still answered with 200; only an unknown broadcast is a 404. Not send-class: over MCP no mcp:send.
        """
        # The instant the broadcast is planned to start at: the Send cap and the Provider limit are judged at it, and the scheduled broadcasts that start earlier count. Absent judges a draft now and a scheduled broadcast at its own time; a time in the past counts as now. A local-time schedule starts when its date and time come at the offset +14:00
        at: Optional[datetime.datetime] = None

    
    @dataclass
    class ReviewRequestBuilderGetRequestConfiguration(RequestConfiguration[ReviewRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

