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
    from .....models.organization_workspace_resource import OrganizationWorkspaceResource
    from .....models.problem_details import ProblemDetails
    from .....models.update_organization_workspace_input import UpdateOrganizationWorkspaceInput
    from .memberships.memberships_request_builder import MembershipsRequestBuilder

class WithWorkspaceItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /organizations/{organizationId}/workspaces/{workspaceId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithWorkspaceItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/organizations/{organizationId}/workspaces/{workspaceId}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[OrganizationWorkspaceResource]:
        """
        Read a Workspace of the Organization. The answer's `ETag` is its Revision
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[OrganizationWorkspaceResource]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from .....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .....models.organization_workspace_resource import OrganizationWorkspaceResource

        return await self.request_adapter.send_async(request_info, OrganizationWorkspaceResource, error_mapping)
    
    async def patch(self,body: UpdateOrganizationWorkspaceInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[OrganizationWorkspaceResource]:
        """
        Rename a live Workspace of the Organization. Requires `If-Match`. Recorded in the Workspace'sAudit log
        param body: The body of a rename
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[OrganizationWorkspaceResource]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_patch_request_information(
            body, request_configuration
        )
        from .....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "412": ProblemDetails,
            "428": ProblemDetails,
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .....models.organization_workspace_resource import OrganizationWorkspaceResource

        return await self.request_adapter.send_async(request_info, OrganizationWorkspaceResource, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Read a Workspace of the Organization. The answer's `ETag` is its Revision
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_patch_request_information(self,body: UpdateOrganizationWorkspaceInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Rename a live Workspace of the Organization. Requires `If-Match`. Recorded in the Workspace'sAudit log
        param body: The body of a rename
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
    
    def with_url(self,raw_url: str) -> WithWorkspaceItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithWorkspaceItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithWorkspaceItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def memberships(self) -> MembershipsRequestBuilder:
        """
        The memberships property
        """
        from .memberships.memberships_request_builder import MembershipsRequestBuilder

        return MembershipsRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithWorkspaceItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithWorkspaceItemRequestBuilderPatchRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

