from __future__ import annotations

from PySide6.QtWidgets import QComboBox, QWidget


def fix_combo(combo: QComboBox) -> None:
    """
    Apply consistent styling to a QComboBox without replacing
    Qt's native popup view.

    Keeping the native view avoids platform-specific rendering
    problems on Linux/X11.
    """

    combo.setStyleSheet("""
        QComboBox {
            background-color: #2B2B31;
            color: #E4E4E8;
            border: 1px solid #4A4A50;
            border-radius: 6px;
            padding: 6px 10px;
            min-height: 34px;
        }

        QComboBox:hover {
            border-color: #5A5A62;
        }

        QComboBox:focus {
            border-color: #6C6CF0;
        }

        QComboBox::drop-down {
            width: 32px;
            border: none;
        }

        QComboBox QAbstractItemView {
            background-color: #2B2B31;
            color: #E4E4E8;
            border: 1px solid #4A4A50;
            padding: 4px;
            outline: none;
            selection-background-color: #2A2A3A;
            selection-color: #E4E4E8;
        }

        QComboBox QAbstractItemView::item {
            min-height: 34px;
            padding: 6px 14px;
            color: #E4E4E8;
            background-color: #2B2B31;
        }

        QComboBox QAbstractItemView::item:hover {
            background-color: #35353B;
            color: #E4E4E8;
        }

        QComboBox QAbstractItemView::item:selected {
            background-color: #2A2A3A;
            color: #E4E4E8;
        }
    """)


def fix_all_combos(root: QWidget) -> None:
    """Apply combo styling to every QComboBox in the widget tree."""

    for combo in root.findChildren(QComboBox):
        fix_combo(combo)