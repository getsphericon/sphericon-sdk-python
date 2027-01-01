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
    from ...models.campaign_report import CampaignReport
    from ...models.problem_details import ProblemDetails

class CampaignsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /analytics/campaigns
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CampaignsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/analytics/campaigns{?from,page,pageSize,to}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[CampaignsRequestBuilderGetQueryParameters]] = None) -> Optional[CampaignReport]:
        """
        Read what each campaign cost and brought over a period, the last 30 days without dates. An Orderbelongs to the last source before it that is not direct, within the Ad window. This is another rulethan that of `attributedRevenue`, the credit of messages: an Order may stand in both, so never addthe two up. Never add up amounts of two currencies.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CampaignReport]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.campaign_report import CampaignReport

        return await self.request_adapter.send_async(request_info, CampaignReport, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[CampaignsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Read what each campaign cost and brought over a period, the last 30 days without dates. An Orderbelongs to the last source before it that is not direct, within the Ad window. This is another rulethan that of `attributedRevenue`, the credit of messages: an Order may stand in both, so never addthe two up. Never add up amounts of two currencies.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> CampaignsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: CampaignsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return CampaignsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class CampaignsRequestBuilderGetQueryParameters():
        """
        Read what each campaign cost and brought over a period, the last 30 days without dates. An Orderbelongs to the last source before it that is not direct, within the Ad window. This is another rulethan that of `attributedRevenue`, the credit of messages: an Order may stand in both, so never addthe two up. Never add up amounts of two currencies.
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
        
        # The first Report day, a date in the Workspace time zone. Without it, the 30 days that end on `to`.
        from_: Optional[datetime.date] = None

        # From 1; a page past the last one is empty
        page: Optional[int] = None

        # Most items on the page
        page_size: Optional[int] = None

        # The last Report day, included, at most 366 days from `from`. Not after today, and today without it.
        to: Optional[datetime.date] = None

    
    @dataclass
    class CampaignsRequestBuilderGetRequestConfiguration(RequestConfiguration[CampaignsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

