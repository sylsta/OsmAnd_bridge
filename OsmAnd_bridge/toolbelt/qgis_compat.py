#! python3  # noqa: E265

"""PyQGIS calls that changed between QGIS 3.22 and QGIS 4.

The plugin supports QGIS 3.22 to 4.x: each helper uses the current API when it
exists and falls back to the former one, deprecated and removed in QGIS 5.
"""

from qgis.core import Qgis, QgsField, QgsRectangle, QgsSymbolLayer, QgsVectorFileWriter, QgsWkbTypes
from qgis.PyQt.QtCore import QMetaType, QVariant

# QgsField(name, QMetaType.Type) exists since QGIS 3.38; QVariant.Type is deprecated since then
_FIELD_TYPES_QMETATYPE = Qgis.QGIS_VERSION_INT >= 33800


def _meta_type(name: str):
    try:  # PyQt6, and PyQt5 when the enum is scoped
        return getattr(QMetaType.Type, name)
    except AttributeError:  # PyQt5
        return getattr(QMetaType, name)


def new_field(name: str, field_type: str) -> QgsField:
    """Return a QgsField of type "string", "double", "int" or "bool"."""
    if _FIELD_TYPES_QMETATYPE:
        meta_names = {"string": "QString", "double": "Double", "int": "Int", "bool": "Bool"}
        return QgsField(name, _meta_type(meta_names[field_type]))
    variant_names = {"string": "String", "double": "Double", "int": "Int", "bool": "Bool"}
    return QgsField(name, getattr(QVariant, variant_names[field_type]))


def null_rectangle() -> QgsRectangle:
    """Return an empty extent, ready to be combined with layer extents.

    QgsRectangle.setMinimal() is deprecated since QGIS 3.34, replaced by setNull().
    """
    rectangle = QgsRectangle()
    if hasattr(rectangle, "setNull"):
        rectangle.setNull()
    else:  # QGIS < 3.34
        rectangle.setMinimal()
    return rectangle


def no_geometry_type():
    """Geometry type of a table without geometry (Qgis.WkbType since QGIS 3.30)."""
    try:
        return Qgis.WkbType.NoGeometry
    except AttributeError:  # QGIS < 3.30
        return QgsWkbTypes.NoGeometry


def symbol_layer_property(name: str):
    """Data-defined property of a symbol layer, e.g. "FillColor" or "StrokeColor"."""
    try:  # QGIS >= 3.30
        return getattr(QgsSymbolLayer.Property, name)
    except AttributeError:
        return getattr(QgsSymbolLayer, f"Property{name}")


def create_or_overwrite_layer():
    """QgsVectorFileWriter action that adds a layer to an existing file (or replaces it)."""
    try:
        return QgsVectorFileWriter.ActionOnExistingFile.CreateOrOverwriteLayer
    except AttributeError:  # older PyQGIS: unscoped enum
        return QgsVectorFileWriter.CreateOrOverwriteLayer


def writer_no_error():
    """QgsVectorFileWriter "no error" value. Compare with it: under PyQt6 an enum is always true."""
    try:
        return QgsVectorFileWriter.WriterError.NoError
    except AttributeError:  # older PyQGIS: unscoped enum
        return QgsVectorFileWriter.NoError


def write_vector_layer(layer, path: str, transform_context, options) -> None:
    """Write a layer with QgsVectorFileWriter.writeAsVectorFormatV3 (since QGIS 3.20).

    writeAsVectorFormatV2() is deprecated since QGIS 3.20.

    :raises RuntimeError: when the layer cannot be written
    """
    result = QgsVectorFileWriter.writeAsVectorFormatV3(layer, path, transform_context, options)
    error, message = result[0], result[1]
    if error != writer_no_error():
        raise RuntimeError(f"cannot write {options.layerName} into {path}: {message}")
