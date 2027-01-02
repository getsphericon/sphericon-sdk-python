from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .undo.undo_request_builder import UndoRequestBuilder

class WithAdSpendLoadItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /ad-spend-loads/{adSpendLoadId}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithAdSpendLoadItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/ad-spend-loads/{adSpendLoadId}", path_parameters)
    
    @property
    def undo(self) -> UndoRequestBuilder:
        """
        The undo property
        """
        from .undo.undo_request_builder import UndoRequestBuilder

        return UndoRequestBuilder(self.request_adapter, self.path_parameters)
    

