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
    from ..models.ad_spend_page import AdSpendPage
    from ..models.problem_details import ProblemDetails
    from .batch.batch_request_builder import BatchRequestBuilder
    from .item.with_ad_spend_item_request_builder import WithAdSpendItemRequestBuilder

class AdSpendRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad-spend
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new AdSpendRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad-spend{?from,page,pageSize,to}", path_parameters)
    
    def by_ad_spend_id(self,ad_spend_id: str) -> WithAdSpendItemRequestBuilder:
        """
        Gets an item from the sphericon.generated.adSpend.item collection
        param ad_spend_id: Unique identifier: it stays when the row is sent again
        Returns: WithAdSpendItemRequestBuilder
        """
        if ad_spend_id is None:
            raise TypeError("ad_spend_id cannot be null.")
        from .item.with_ad_spend_item_request_builder import WithAdSpendItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["adSpendId"] = ad_spend_id
        return WithAdSpendItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[AdSpendRequestBuilderGetQueryParameters]] = None) -> Optional[AdSpendPage]:
        """
        List what advertising campaigns spent, a row for a campaign and a day, the latest day first
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[AdSpendPage]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.ad_spend_page import AdSpendPage

        return await self.request_adapter.send_async(request_info, AdSpendPage, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[AdSpendRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        List what advertising campaigns spent, a row for a campaign and a day, the latest day first
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> AdSpendRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: AdSpendRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return AdSpendRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def batch(self) -> BatchRequestBuilder:
        """
        The batch property
        """
        from .batch.batch_request_builder import BatchRequestBuilder

        return BatchRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class AdSpendRequestBuilderGetQueryParameters():
        """
        List what advertising campaigns spent, a row for a campaign and a day, the latest day first
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "from_":
                return "from"
            if original_name == "page_size":
                return "pageSize"
            if original_name == "page":
                return "page"
            if original_name == "to":
                return "to"
            return original_name
        
        # The first day to list
        from_: Optional[datetime.date] = None

        # From 1; a page past the last one is empty
        page: Optional[int] = None

        # Most items on the page
        page_size: Optional[int] = None

        # The last day to list
        to: Optional[datetime.date] = None

    
    @dataclass
    class AdSpendRequestBuilderGetRequestConfiguration(RequestConfiguration[AdSpendRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

