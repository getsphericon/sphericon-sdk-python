from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .whats_app_button_kind import WhatsAppButtonKind
    from .whats_app_template_variable import WhatsAppTemplateVariable

@dataclass
class WhatsAppTemplateButton(AdditionalDataHolder, BackedModel, Parsable):
    """
    One button of a template
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # Whether `{{ unsubscribe_url }}` in the suffix would make a broken link, which Schedule and Publish refuse: the button's URL is on the tracking domain and is not the start of the unsubscribe link. With this and `opensUnsubscribeLink` both false the whole link is added to the button's URL
    breaks_unsubscribe_link: Optional[bool] = None
    # The button's place among the template's buttons, from 0
    index: Optional[int] = None
    # What the button does
    kind: Optional[WhatsAppButtonKind] = None
    # Whether `{{ unsubscribe_url }}` in the suffix opens the unsubscribe page: the button's URL is the start of the unsubscribe link
    opens_unsubscribe_link: Optional[bool] = None
    # Whether a tap on the button unsubscribes the person: a quick reply whose label is the opt-out of a marketing template. A tap on any other button is an ordinary reply
    opt_out: Optional[bool] = None
    # The number of a phone button, else empty
    phone_number: Optional[str] = None
    # The button's label
    text: Optional[str] = None
    # Whether a full link mapped to the suffix is tracked: the button's URL starts with the Workspace's Tracking domain
    tracks_suffix: Optional[bool] = None
    # The URL of a URL button, else empty
    url: Optional[str] = None
    # The URL's variable, whose value is the button's suffix
    variables: Optional[list[WhatsAppTemplateVariable]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WhatsAppTemplateButton:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WhatsAppTemplateButton
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WhatsAppTemplateButton()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .whats_app_button_kind import WhatsAppButtonKind
        from .whats_app_template_variable import WhatsAppTemplateVariable

        from .whats_app_button_kind import WhatsAppButtonKind
        from .whats_app_template_variable import WhatsAppTemplateVariable

        fields: dict[str, Callable[[Any], None]] = {
            "breaksUnsubscribeLink": lambda n : setattr(self, 'breaks_unsubscribe_link', n.get_bool_value()),
            "index": lambda n : setattr(self, 'index', n.get_int_value()),
            "kind": lambda n : setattr(self, 'kind', n.get_enum_value(WhatsAppButtonKind)),
            "opensUnsubscribeLink": lambda n : setattr(self, 'opens_unsubscribe_link', n.get_bool_value()),
            "optOut": lambda n : setattr(self, 'opt_out', n.get_bool_value()),
            "phoneNumber": lambda n : setattr(self, 'phone_number', n.get_str_value()),
            "text": lambda n : setattr(self, 'text', n.get_str_value()),
            "tracksSuffix": lambda n : setattr(self, 'tracks_suffix', n.get_bool_value()),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
            "variables": lambda n : setattr(self, 'variables', n.get_collection_of_object_values(WhatsAppTemplateVariable)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_bool_value("breaksUnsubscribeLink", self.breaks_unsubscribe_link)
        writer.write_int_value("index", self.index)
        writer.write_enum_value("kind", self.kind)
        writer.write_bool_value("opensUnsubscribeLink", self.opens_unsubscribe_link)
        writer.write_bool_value("optOut", self.opt_out)
        writer.write_str_value("phoneNumber", self.phone_number)
        writer.write_str_value("text", self.text)
        writer.write_bool_value("tracksSuffix", self.tracks_suffix)
        writer.write_str_value("url", self.url)
        writer.write_collection_of_object_values("variables", self.variables)
        writer.write_additional_data_value(self.additional_data)
    

