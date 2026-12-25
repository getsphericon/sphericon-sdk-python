from kiota_abstractions.serialization import Parsable, SerializationWriter, SerializationWriterFactory
from kiota_abstractions.store import BackedModel
from kiota_http.httpx_request_adapter import HttpxRequestAdapter


class RequestAdapter(HttpxRequestAdapter):
    """Writes a field set to None as null under the name the API knows it by.

    Kiota writes it under the attribute's name, `first_name` for `firstName`, which the API does not
    know, so the field would keep its value.
    """

    def get_serialization_writer_factory(self) -> SerializationWriterFactory:
        return _NullsByWireName(super().get_serialization_writer_factory())


class _NullsByWireName(SerializationWriterFactory):
    def __init__(self, factory: SerializationWriterFactory) -> None:
        self._factory = factory

    def get_valid_content_type(self) -> str:
        return self._factory.get_valid_content_type()

    def get_serialization_writer(self, content_type: str) -> SerializationWriter:
        writer = self._factory.get_serialization_writer(content_type)
        # In place of Kiota's callback, which does nothing but write these nulls.
        writer.on_start_object_serialization = _write_nulls
        return writer


def _write_nulls(model: Parsable, writer: SerializationWriter) -> None:
    if isinstance(model, BackedModel) and model.backing_store:
        for attribute in model.backing_store.enumerate_keys_for_values_changed_to_null():
            writer.write_null_value(_wire_name(model, attribute))


def _wire_name(model: Parsable, attribute: str) -> str:
    """The attribute's name in the contract: `firstName` for `first_name`, `from` for `from_`."""
    return next(name for name in model.get_field_deserializers() if _letters(name) == _letters(attribute))


def _letters(name: str) -> str:
    return "".join(filter(str.isalnum, name)).lower()
