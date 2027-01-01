from __future__ import annotations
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
    from .....models.ad_spend_reading import AdSpendReading
    from .....models.problem_details import ProblemDetails
    from .....models.settle_ad_spend_overlap_input import SettleAdSpendOverlapInput

class SettleOverlapRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /connections/{connectionId}/ad-spend-reading/settle-overlap
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SettleOverlapRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/connections/{connectionId}/ad-spend-reading/settle-overlap", path_parameters)
    
    async def post(self,body: SettleAdSpendOverlapInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[AdSpendReading]:
        """
        Go on with a reading that waits for a choice, and say what becomes of the spend given in the places of `overlap`, now and in later reads. Refused with `409` when none waits, or when other places wait than `places` names: read them again. A paused reading takes the choice too.
        param body: Request body for settling an overlap of ad spend.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[AdSpendReading]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from .....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .....models.ad_spend_reading import AdSpendReading

        return await self.request_adapter.send_async(request_info, AdSpendReading, error_mapping)
    
    def to_post_request_information(self,body: SettleAdSpendOverlapInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Go on with a reading that waits for a choice, and say what becomes of the spend given in the places of `overlap`, now and in later reads. Refused with `409` when none waits, or when other places wait than `places` names: read them again. A paused reading takes the choice too.
        param body: Request body for settling an overlap of ad spend.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> SettleOverlapRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: SettleOverlapRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return SettleOverlapRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class SettleOverlapRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

