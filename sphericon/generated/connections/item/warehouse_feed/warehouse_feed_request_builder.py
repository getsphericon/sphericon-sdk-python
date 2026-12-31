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
    from ....models.problem_details import ProblemDetails
    from ....models.update_warehouse_feed_input import UpdateWarehouseFeedInput
    from ....models.warehouse_feed import WarehouseFeed
    from .load.load_request_builder import LoadRequestBuilder
    from .pause.pause_request_builder import PauseRequestBuilder
    from .resume.resume_request_builder import ResumeRequestBuilder
    from .start_over.start_over_request_builder import StartOverRequestBuilder
    from .sync_runs.sync_runs_request_builder import SyncRunsRequestBuilder
    from .turn_off.turn_off_request_builder import TurnOffRequestBuilder
    from .turn_on.turn_on_request_builder import TurnOnRequestBuilder

class WarehouseFeedRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /connections/{connectionId}/warehouse-feed
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WarehouseFeedRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/connections/{connectionId}/warehouse-feed", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[WarehouseFeed]:
        """
        Read the state of the Connection's Warehouse feed.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WarehouseFeed]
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
        from ....models.warehouse_feed import WarehouseFeed

        return await self.request_adapter.send_async(request_info, WarehouseFeed, error_mapping)
    
    async def patch(self,body: UpdateWarehouseFeedInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[WarehouseFeed]:
        """
        Change how often the tables are loaded.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[WarehouseFeed]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        from ....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.warehouse_feed import WarehouseFeed

        return await self.request_adapter.send_async(request_info, WarehouseFeed, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Read the state of the Connection's Warehouse feed.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_patch_request_information(self,body: UpdateWarehouseFeedInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Change how often the tables are loaded.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PATCH, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/merge-patch+json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> WarehouseFeedRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WarehouseFeedRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WarehouseFeedRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def load(self) -> LoadRequestBuilder:
        """
        The load property
        """
        from .load.load_request_builder import LoadRequestBuilder

        return LoadRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def pause(self) -> PauseRequestBuilder:
        """
        The pause property
        """
        from .pause.pause_request_builder import PauseRequestBuilder

        return PauseRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def resume(self) -> ResumeRequestBuilder:
        """
        The resume property
        """
        from .resume.resume_request_builder import ResumeRequestBuilder

        return ResumeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def start_over(self) -> StartOverRequestBuilder:
        """
        The startOver property
        """
        from .start_over.start_over_request_builder import StartOverRequestBuilder

        return StartOverRequestBuilder(self.request_adapter, self.path_parameters)
    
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
    class WarehouseFeedRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WarehouseFeedRequestBuilderPatchRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

