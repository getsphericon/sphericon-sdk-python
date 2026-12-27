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
    from ..models.message_delivery_state import MessageDeliveryState
    from ..models.message_kind import MessageKind
    from ..models.message_page import MessagePage
    from ..models.problem_details import ProblemDetails
    from .item.with_message_item_request_builder import WithMessageItemRequestBuilder

class MessagesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /messages
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new MessagesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/messages{?automationId,broadcastId,createdAfter,createdBefore,deliveryState,kind,page,pageSize}", path_parameters)
    
    def by_message_id(self,message_id: str) -> WithMessageItemRequestBuilder:
        """
        Gets an item from the sphericon.generated.messages.item collection
        param message_id: Unique identifier
        Returns: WithMessageItemRequestBuilder
        """
        if message_id is None:
            raise TypeError("message_id cannot be null.")
        from .item.with_message_item_request_builder import WithMessageItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["messageId"] = message_id
        return WithMessageItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[MessagesRequestBuilderGetQueryParameters]] = None) -> Optional[MessagePage]:
        """
        List the Workspace's messages of every kind and Channel, newest first: what was sent, and what wasskipped or failed and why. No filter takes an address: find the Contact with`POST /contacts/lookups`, then list its messages.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[MessagePage]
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
        from ..models.message_page import MessagePage

        return await self.request_adapter.send_async(request_info, MessagePage, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[MessagesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        List the Workspace's messages of every kind and Channel, newest first: what was sent, and what wasskipped or failed and why. No filter takes an address: find the Contact with`POST /contacts/lookups`, then list its messages.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> MessagesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: MessagesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return MessagesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class MessagesRequestBuilderGetQueryParameters():
        """
        List the Workspace's messages of every kind and Channel, newest first: what was sent, and what wasskipped or failed and why. No filter takes an address: find the Contact with`POST /contacts/lookups`, then list its messages.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "automation_id":
                return "automationId"
            if original_name == "broadcast_id":
                return "broadcastId"
            if original_name == "created_after":
                return "createdAfter"
            if original_name == "created_before":
                return "createdBefore"
            if original_name == "delivery_state":
                return "deliveryState"
            if original_name == "page_size":
                return "pageSize"
            if original_name == "kind":
                return "kind"
            if original_name == "page":
                return "page"
            return original_name
        
        # Only the messages of this Automation
        automation_id: Optional[str] = None

        # Only the messages of this Broadcast
        broadcast_id: Optional[str] = None

        # Only the messages whose send was decided at or after this time (`createdAt`)
        created_after: Optional[datetime.datetime] = None

        # Only the messages whose send was decided strictly before this time (`createdAt`)
        created_before: Optional[datetime.datetime] = None

        # Only the messages in this delivery state now
        delivery_state: Optional[MessageDeliveryState] = None

        # Only the messages this asked for
        kind: Optional[MessageKind] = None

        # The number of the page, from 1: 1 when absent. A page past the last one is empty
        page: Optional[int] = None

        # Most items on the page: 25 when absent, at most 100; a larger size is refused
        page_size: Optional[int] = None

    
    @dataclass
    class MessagesRequestBuilderGetRequestConfiguration(RequestConfiguration[MessagesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

