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
    from ....models.ad_spend_reading import AdSpendReading
    from ....models.problem_details import ProblemDetails
    from .read.read_request_builder import ReadRequestBuilder
    from .settle_overlap.settle_overlap_request_builder import SettleOverlapRequestBuilder
    from .sync_runs.sync_runs_request_builder import SyncRunsRequestBuilder
    from .turn_off.turn_off_request_builder import TurnOffRequestBuilder
    from .turn_on.turn_on_request_builder import TurnOnRequestBuilder

class AdSpendReadingRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /connections/{connectionId}/ad-spend-reading
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new AdSpendReadingRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/connections/{connectionId}/ad-spend-reading", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[AdSpendReading]:
        """
        Read whether and how the Connection's ad spend is read.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[AdSpendReading]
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
        from ....models.ad_spend_reading import AdSpendReading

        return await self.request_adapter.send_async(request_info, AdSpendReading, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Read whether and how the Connection's ad spend is read.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> AdSpendReadingRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: AdSpendReadingRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return AdSpendReadingRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def read(self) -> ReadRequestBuilder:
        """
        The read property
        """
        from .read.read_request_builder import ReadRequestBuilder

        return ReadRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def settle_overlap(self) -> SettleOverlapRequestBuilder:
        """
        The settleOverlap property
        """
        from .settle_overlap.settle_overlap_request_builder import SettleOverlapRequestBuilder

        return SettleOverlapRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def sync_runs(self) -> SyncRunsRequestBuilder:
        """
        The syncRuns property
        """
        from .sync_runs.sync_runs_request_builder import SyncRunsRequestBuilder

        return SyncRunsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def turn_off(self) -> TurnOffRequestBuilder:
        """
        The turnOff property
        """
        from .turn_off.turn_off_request_builder import TurnOffRequestBuilder

        return TurnOffRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def turn_on(self) -> TurnOnRequestBuilder:
        """
        The turnOn property
        """
        from .turn_on.turn_on_request_builder import TurnOnRequestBuilder

        return TurnOnRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class AdSpendReadingRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

