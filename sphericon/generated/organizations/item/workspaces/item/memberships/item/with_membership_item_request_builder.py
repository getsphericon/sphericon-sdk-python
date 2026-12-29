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
    from .......models.organization_membership_resource import OrganizationMembershipResource
    from .......models.problem_details import ProblemDetails
    from .......models.update_organization_membership_input import UpdateOrganizationMembershipInput

class WithMembershipItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /organizations/{organizationId}/workspaces/{workspaceId}/memberships/{membershipId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithMembershipItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/organizations/{organizationId}/workspaces/{workspaceId}/memberships/{membershipId}", path_parameters)
    
    async def patch(self,body: UpdateOrganizationMembershipInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[OrganizationMembershipResource]:
        """
        Change a person's Role in one Workspace between `member` and `admin`. An Owner's Role is notchanged here (409), nor a Deactivated member's. Recorded in the Workspace's Audit log
        param body: The body of a Role change
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[OrganizationMembershipResource]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        from .......models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .......models.organization_membership_resource import OrganizationMembershipResource

        return await self.request_adapter.send_async(request_info, OrganizationMembershipResource, error_mapping)
    
    def to_patch_request_information(self,body: UpdateOrganizationMembershipInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Change a person's Role in one Workspace between `member` and `admin`. An Owner's Role is notchanged here (409), nor a Deactivated member's. Recorded in the Workspace's Audit log
        param body: The body of a Role change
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
    
    def with_url(self,raw_url: str) -> WithMembershipItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithMembershipItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithMembershipItemRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class WithMembershipItemRequestBuilderPatchRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

