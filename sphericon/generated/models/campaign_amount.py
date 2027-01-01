from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from kiota_abstractions.store import BackedModel, BackingStore, BackingStoreFactorySingleton
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class CampaignAmount(AdditionalDataHolder, BackedModel, Parsable):
    """
    An amount of money in its currency
    """
    # Stores model information.
    backing_store: BackingStore = field(default_factory=BackingStoreFactorySingleton(backing_store_factory=None).backing_store_factory.create_backing_store, repr=False)

    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)
    # An exact amount of money: a decimal in the main unit of its currency, with all the places ISO 4217gives that currency, such as `1234.00` for USD and `1234` for JPY. It is a string, so no parserreads it as a binary float; the currency is in the same response. Negative when refunds outweighsales.
    amount: Optional[str] = None
    # An ISO 4217 alphabetic currency code in capitals, such as `EUR`. Which codes exist is decidedby the server, which refuses an unknown one with a reason.
    currency: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CampaignAmount:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CampaignAmount
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CampaignAmount()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_str_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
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
        writer.write_str_value("amount", self.amount)
        writer.write_str_value("currency", self.currency)
        writer.write_additional_data_value(self.additional_data)
    

