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
    from ....models.created_organization_invitations import CreatedOrganizationInvitations
    from ....models.create_organization_invitations_input import CreateOrganizationInvitationsInput
    from ....models.problem_details import ProblemDetails

class InvitationsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /organizations/{organizationId}/invitations
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new InvitationsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/organizations/{organizationId}/invitations", path_parameters)
    
    async def post(self,body: CreateOrganizationInvitationsInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreatedOrganizationInvitations]:
        """
        Invite addresses into several Workspaces: each gets one email and one link that admits to allof them. A Workspace the address is already a member of is skipped and named. The Invitationswork while this token does. 404 for a Workspace that is not the Organization's; 409 for one thatis suspended or deleted, and past the daily limit of invited addresses, which counts an addressonce however many Workspaces it names. When the answer of a request with an `Idempotency-Key`was lost on the server, a repeat answers what that request invited and sends no email
        param body: Addresses to invite into several Workspaces of the Organization at once
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreatedOrganizationInvitations]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ....models.problem_details import ProblemDetails

        error_mapping: dict[str, type[ParsableFactory]] = {
            "429": ProblemDetails,
            "XXX": ProblemDetails,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.created_organization_invitations import CreatedOrganizationInvitations

        return await self.request_adapter.send_async(request_info, CreatedOrganizationInvitations, error_mapping)
    
    def to_post_request_information(self,body: CreateOrganizationInvitationsInput, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Invite addresses into several Workspaces: each gets one email and one link that admits to allof them. A Workspace the address is already a member of is skipped and named. The Invitationswork while this token does. 404 for a Workspace that is not the Organization's; 409 for one thatis suspended or deleted, and past the daily limit of invited addresses, which counts an addressonce however many Workspaces it names. When the answer of a request with an `Idempotency-Key`was lost on the server, a repeat answers what that request invited and sends no email
        param body: Addresses to invite into several Workspaces of the Organization at once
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
    
    def with_url(self,raw_url: str) -> InvitationsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: InvitationsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return InvitationsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class InvitationsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

