from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .item.with_membership_item_request_builder import WithMembershipItemRequestBuilder

class MembershipsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /organizations/{organizationId}/workspaces/{workspaceId}/memberships
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new MembershipsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/organizations/{organizationId}/workspaces/{workspaceId}/memberships", path_parameters)
    
    def by_membership_id(self,membership_id: str) -> WithMembershipItemRequestBuilder:
        """
        Gets an item from the sphericon.generated.organizations.item.workspaces.item.memberships.item collection
        param membership_id: The id of the Membership
        Returns: WithMembershipItemRequestBuilder
        """
        if membership_id is None:
            raise TypeError("membership_id cannot be null.")
        from .item.with_membership_item_request_builder import WithMembershipItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["membershipId"] = membership_id
        return WithMembershipItemRequestBuilder(self.request_adapter, url_tpl_params)
    

