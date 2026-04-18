import ctypes
import sys
from pathlib import Path
from dataclasses import dataclass
from typing import List, Sequence


APP_NAME = "Comment Tool"
APP_VERSION = "2.2"


def app_root() -> Path:
    if getattr(sys, "frozen", False):
        return Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent))
    return Path(__file__).resolve().parent


def resource_path(*parts: str) -> str:
    return str(app_root().joinpath(*parts))


@dataclass
class CommentState:
    case_status: str = ""
    referral: str = ""
    open_search: str = ""
    unconfirmed_tpep: str = ""
    fpep_multi_entities: bool = False
    oopa_case: str = ""
    standard_false_pep: bool = False
    former_pep: bool = False
    argentina_apn: bool = False
    argentina_category: str = ""
    mexico_exceptional: bool = False
    mexico_variant: str = ""
    mexico_position: str = ""
    mexico_email: str = ""
    dd_value: str = ""
    idv_available: bool = False
    idv_text: str = ""
    db_false_pep: bool = False
    db_cams_id: bool = False
    db_japanese_verified: bool = False
    entity_text: str = ""
    enable_two_reasons: bool = False
    false_matched: bool = False
    middle_ranking_entity: bool = False
    false_reason_1: str = ""
    false_reason_2: str = ""
    outreach_phone: bool = False
    outreach_email: bool = False
    phone_text: str = ""
    email_text: str = ""
    date_text: str = ""
    attempt: str = ""
    doc_id: bool = False
    doc_sof: bool = False
    doc_poa: bool = False
    doc_pop: bool = False
    doc_pep: bool = False
    doc_fiscal: bool = False
    case_outcome: str = ""
    dup_case: bool = False
    dup_case_text: str = ""
    mixed_profile: bool = False
    mixed_profile_text: str = ""
    txn_not_paid: bool = False
    rework_lvl1: bool = False
    test_case: bool = False
    entity_no_longer: bool = False
    created_cancelled: bool = False
    created_validation: bool = False
    created_existing: bool = False


class CommentGenerator:
    @staticmethod
    def build(state: CommentState) -> str:
        lines: List[str] = []
        lines.extend(CommentGenerator.build_main_comment(state))
        lines.extend(CommentGenerator.build_other_comments(state))
        lines.extend(CommentGenerator.build_due_diligence(state))
        lines.extend(CommentGenerator.build_digital_banking(state))
        lines.extend(CommentGenerator.build_entity_false_match(state))
        lines.extend(CommentGenerator.build_outreach(state))
        lines.extend(CommentGenerator.build_special_scenarios(state))
        final_text = "\n\n".join([line for line in lines if line.strip()]).strip()
        return final_text or "No inputs selected."

    @staticmethod
    def build_main_comment(state: CommentState) -> List[str]:
        lines: List[str] = []
        if state.case_status:
            lines.append(f"Case status: {state.case_status}.")
        if state.referral:
            lines.append(f"Source of referral: {state.referral}.")
        if state.open_search:
            lines.append(state.open_search)
        if state.unconfirmed_tpep:
            lines.append(state.unconfirmed_tpep)
        if state.fpep_multi_entities:
            lines.append("No PDF with entities attached as per multiple entities available under FPE.")
        if state.oopa_case:
            lines.append(state.oopa_case)
        if state.standard_false_pep:
            lines.append(
                "Consumer reviewed due to: Existing PEP entity. Consumer considered as False PEP as no data indicates otherwise. "
                "No match against the PEP entity list. Risk lv: Medium. No iWatch nor FSC data found. Customer approved without outreach."
            )
        return lines

    @staticmethod
    def build_other_comments(state: CommentState) -> List[str]:
        lines: List[str] = []
        if state.former_pep:
            lines.append(
                "This consumer was reviewed as a result of being TPEP. Findings in Accuity or internet search confirms customer's end position. "
                "Adverse media search was performed, and no additional possible suspicious activity has been identified. At this time, the case will be closed, "
                "and customer will be approved as he is no longer considered as a PEP due to the end date of a position."
            )
        if state.argentina_apn:
            category = state.argentina_category.strip() or "[category to be added manually]"
            lines.append(
                "Manual case was created as per Argentina Compliance report on APN Inbound SDQ customers. "
                f"Customer's Self-declaration indicates customer's PEP category as: {category}. "
                "At this time, the case will be closed, and the consumer will be considered as a False PEP as the consumer does not hold diplomatic ID, "
                "email/address of the consumer and occupation does not indicate PEP status. Additionally, no match was identified via systematic screening "
                "against the PEP list. No additional measures required."
            )
        if state.mexico_exceptional:
            position = state.mexico_position.strip() or "[position to be added manually]"
            email = state.mexico_email.strip() or "email@abc.com"
            if state.mexico_variant == "With email sent":
                lines.append(
                    "Mexico exceptional handling\n"
                    f"TPEP: {position}. No PEP form nor Pivot filled at this time. Email sent to {email}. RTRA block due to incomplete ECDD."
                )
            else:
                lines.append(
                    "Mexico exceptional handling\n"
                    f"TPEP: {position}. No PEP form nor Pivot filled at this time. RTRA block due to incomplete ECDD."
                )
        return lines

    @staticmethod
    def build_due_diligence(state: CommentState) -> List[str]:
        lines: List[str] = []
        if state.dd_value:
            lines.append(state.dd_value)
        if state.idv_available:
            idv_case = state.idv_text.strip() or "not specified"
            lines.append(f"IDV case available: {idv_case}.")
        return lines

    @staticmethod
    def build_digital_banking(state: CommentState) -> List[str]:
        lines: List[str] = []
        if state.db_false_pep:
            lines.append(
                "Consumer reviewed due to: Existing PEP entity. Consumer considered as False PEP as no data indicates otherwise. "
                "No match against the PEP entity list. Risk lv: Medium. No iWatch nor FSC data found. Customer approved without outreach."
            )
        if state.db_cams_id:
            lines.append(
                "As per CAMS review, customer’s ID is verified. As per Manager’s authorization, there is no need for ID document translation."
            )
        if state.db_japanese_verified:
            lines.append(
                "As per Manager's authorization, since customer's profile is verified in Pharos, there is no need to request ID doc translation and attach it to the case."
            )
        return lines

    @staticmethod
    def build_entity_false_match(state: CommentState) -> List[str]:
        lines: List[str] = []
        bits: List[str] = []
        if state.entity_text.strip():
            bits.append(f"Entity: {state.entity_text.strip()}")
        if state.false_matched:
            bits.append("False match confirmed")
        if state.middle_ranking_entity:
            bits.append("middle ranking")
        if state.false_reason_1.strip():
            bits.append(f"reason 1: {state.false_reason_1.strip()}")
        if state.enable_two_reasons and state.false_reason_2.strip():
            bits.append(f"reason 2: {state.false_reason_2.strip()}")
        if bits:
            lines.append("Entity false match - " + "; ".join(bits) + ".")
        return lines

    @staticmethod
    def build_outreach(state: CommentState) -> List[str]:
        lines: List[str] = []
        fragments: List[str] = []
        if state.outreach_phone:
            phone = state.phone_text.strip() or "[phone number]"
            date = state.date_text.strip() or "[date]"
            attempt = state.attempt.strip() or "[attempt]"
            fragments.append(f"Phone number {phone}, Date {date}, {attempt}.")
        if state.outreach_email:
            email = state.email_text.strip() or "[email]"
            docs: List[str] = []
            if state.doc_id:
                docs.append("ID")
            if state.doc_sof:
                docs.append("SOF")
            if state.doc_poa:
                docs.append("POA")
            if state.doc_pop:
                docs.append("POP")
            if state.doc_pep:
                docs.append("PEP questionnaire")
            if state.doc_fiscal:
                docs.append("Fiscal code")
            docs_text = "; ".join(docs) if docs else "supporting documentation"
            fragments.append(f"Email has been sent to {email}, requesting to provide the following documents: {docs_text}.")
        if state.case_outcome.strip():
            fragments.append(state.case_outcome.strip())
        if fragments:
            lines.append(" ".join(fragments))
        return lines

    @staticmethod
    def build_special_scenarios(state: CommentState) -> List[str]:
        lines: List[str] = []
        special: List[str] = []
        if state.dup_case:
            note = state.dup_case_text.strip()
            special.append(f"Duplicated case{(': ' + note) if note else ''}")
        if state.mixed_profile:
            note = state.mixed_profile_text.strip()
            special.append(f"Mixed profile{(': ' + note) if note else ''}")
        if state.txn_not_paid:
            special.append("Txn not paid to SDQ counterparty")
        if state.rework_lvl1:
            special.append("Rework for level 1")
        if state.test_case:
            special.append("Test case")
        if state.entity_no_longer:
            special.append("Entity no longer available")
        if state.created_cancelled:
            special.append("Created in error (cancelled txn)")
        if state.created_validation:
            special.append("Created in error (txn validation failed)")
        if state.created_existing:
            special.append("Created in error (existing ECDD)")
        if special:
            lines.append("Special scenarios: " + "; ".join(special) + ".")
        return lines


def run_tests() -> None:
    state = CommentState()
    assert CommentGenerator.build(state) == "No inputs selected."

    state = CommentState(
        case_status="TPEP",
        referral="OCMI",
        open_search="Open search performed.",
        unconfirmed_tpep="True PEP – refer to PEP form. Clarification on customer's occupation needed - outreach required.",
    )
    output = CommentGenerator.build(state)
    assert "Case status: TPEP." in output
    assert "Source of referral: OCMI." in output
    assert "Open search performed." in output
    assert "Clarification on customer's occupation needed" in output

    state = CommentState(
        outreach_phone=True,
        outreach_email=True,
        phone_text="+370123",
        email_text="x@example.com",
        date_text="4/7/2026",
        attempt="1st attempt",
        doc_pep=True,
        case_outcome="Case pended till SLA.",
    )
    output = CommentGenerator.build(state)
    assert "Phone number +370123, Date 4/7/2026, 1st attempt." in output
    assert "Email has been sent to x@example.com" in output
    assert "PEP questionnaire" in output
    assert output.endswith("Case pended till SLA.")

    state = CommentState(
        mexico_exceptional=True,
        mexico_variant="With email sent",
        mexico_position="Mayor",
        mexico_email="email@abc.com",
    )
    output = CommentGenerator.build(state)
    assert "Mexico exceptional handling" in output
    assert "TPEP: Mayor." in output
    assert "Email sent to email@abc.com." in output

    state = CommentState(
        false_matched=True,
        entity_text="John Doe",
        false_reason_1="Different name",
        enable_two_reasons=True,
        false_reason_2="Different address",
    )
    output = CommentGenerator.build(state)
    assert "Entity: John Doe" in output
    assert "reason 1: Different name" in output
    assert "reason 2: Different address" in output

    state = CommentState(
        argentina_apn=True,
        argentina_category="Local politician",
    )
    output = CommentGenerator.build(state)
    assert "Argentina Compliance report on APN Inbound SDQ customers" in output
    assert "Local politician" in output

    state = CommentState(
        db_cams_id=True,
        db_japanese_verified=True,
    )
    output = CommentGenerator.build(state)
    assert "As per CAMS review" in output
    assert "profile is verified in Pharos" in output


# --- PySide6 UI, used when available ---
try:
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QAction, QGuiApplication, QIcon
    from PySide6.QtWidgets import (
        QApplication,
        QCheckBox,
        QComboBox,
        QFrame,
        QGridLayout,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QListWidget,
        QMainWindow,
        QMessageBox,
        QPushButton,
        QRadioButton,
        QScrollArea,
        QSizePolicy,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )
    PYSIDE6_AVAILABLE = True
except ModuleNotFoundError:
    PYSIDE6_AVAILABLE = False


STYLE = """
QWidget {
    background: #060606;
    color: #ffd84d;
    font-family: "Segoe UI";
    font-size: 11px;
}
QMainWindow {
    background: #040404;
}
QMenuBar, QMenu {
    background: rgba(12, 12, 12, 0.96);
    color: #ffd84d;
    border: 1px solid rgba(255, 216, 77, 0.30);
}
QMenu::item:selected {
    background: rgba(255, 216, 77, 0.14);
}
QFrame#HeaderBar {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(22, 22, 22, 0.94),
        stop:1 rgba(38, 38, 38, 0.86));
    min-height: 28px;
    max-height: 28px;
    border: 1px solid rgba(255, 216, 77, 0.28);
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
}
QLabel#HeaderText {
    color: #ffe37a;
    font-weight: 700;
    font-size: 12px;
}
QGroupBox {
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 216, 77, 0.32);
    border-radius: 12px;
    margin-top: 8px;
    padding-top: 12px;
    font-weight: 700;
    color: #ffd84d;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 6px 0 6px;
    color: #ffe37a;
}
QLineEdit, QTextEdit, QComboBox, QListWidget {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 216, 77, 0.36);
    border-radius: 10px;
    padding: 4px;
    color: #ffe891;
    selection-background-color: rgba(255, 216, 77, 0.38);
    selection-color: #fff8d6;
}
QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(255, 255, 255, 0.06),
        stop:1 rgba(255, 216, 77, 0.08));
    color: #ffd84d;
    border: 1px solid rgba(255, 216, 77, 0.42);
    border-radius: 12px;
    min-height: 30px;
    padding: 4px 12px;
}
QCheckBox, QRadioButton {
    spacing: 6px;
    color: #ffd84d;
}
QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border: 2px solid #ffd84d;
    background: rgba(255, 255, 255, 0.04);
    border-radius: 4px;
}
QCheckBox::indicator:checked {
    background: #ffd84d;
}
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border: 2px solid #ffd84d;
    background: rgba(255, 255, 255, 0.04);
    border-radius: 8px;
}
QRadioButton::indicator:checked {
    background: #ffd84d;
}
QScrollArea {
    border: none;
    background: transparent;
}
QScrollBar:vertical {
    background: rgba(255, 255, 255, 0.04);
    width: 12px;
    margin: 2px;
    border-radius: 6px;
}
QScrollBar::handle:vertical {
    background: rgba(255, 216, 77, 0.42);
    min-height: 28px;
    border-radius: 6px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
"""


if PYSIDE6_AVAILABLE:
    class DarkGroup(QGroupBox):
        def __init__(self, title: str):
            super().__init__(title)
            self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)


    class CommentToolWindow(QMainWindow):
        def __init__(self):
            super().__init__()
            self.history_items: List[str] = []
            self.setWindowTitle(f"{APP_NAME} v{APP_VERSION}")
            self.resize(1480, 980)
            self.setMinimumSize(1300, 900)
            self.setStyleSheet(STYLE)
            self._build_ui()
            self._build_menu()
            self._apply_window_icon()

        def _apply_window_icon(self):
            icon_path = Path(resource_path("assets", "comment_tool.ico"))
            if icon_path.exists():
                icon = QIcon(str(icon_path))
                self.setWindowIcon(icon)
                app = QGuiApplication.instance()
                if app is not None:
                    app.setWindowIcon(icon)

        def _build_menu(self):
            menu = self.menuBar().addMenu("File")
            clear_action = QAction("Clear", self)
            clear_action.triggered.connect(self.clear_form)
            menu.addAction(clear_action)

            copy_action = QAction("Copy Output", self)
            copy_action.triggered.connect(self.copy_output)
            menu.addAction(copy_action)

            clear_history_action = QAction("Clear History", self)
            clear_history_action.triggered.connect(self.clear_history)
            menu.addAction(clear_history_action)

            about_action = QAction("About", self)
            about_action.triggered.connect(self.show_about)
            menu.addAction(about_action)

        def _build_ui(self):
            root = QWidget()
            self.setCentralWidget(root)
            root_layout = QVBoxLayout(root)
            root_layout.setContentsMargins(10, 8, 10, 10)
            root_layout.setSpacing(8)

            header = QFrame()
            header.setObjectName("HeaderBar")
            header_layout = QHBoxLayout(header)
            header_layout.setContentsMargins(10, 0, 10, 0)
            header_text = QLabel(f"{APP_NAME} v{APP_VERSION}")
            header_text.setObjectName("HeaderText")
            header_layout.addWidget(header_text)
            header_layout.addStretch()
            root_layout.addWidget(header)

            top = QHBoxLayout()
            top.setSpacing(8)
            root_layout.addLayout(top)
            top.addWidget(self._case_status_box(), 1)
            top.addWidget(self._source_referral_box(), 1)
            top.addWidget(self._open_search_box(), 2)

            middle = QHBoxLayout()
            middle.setSpacing(8)
            root_layout.addLayout(middle, 1)

            left_scroll = QScrollArea()
            left_scroll.setWidgetResizable(True)
            left_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
            left_scroll.setFrameShape(QFrame.NoFrame)

            left_panel = QWidget()
            left_col = QVBoxLayout(left_panel)
            right_col = QVBoxLayout()
            left_col.setSpacing(8)
            right_col.setSpacing(8)

            middle.addWidget(left_scroll, 7)
            middle.addLayout(right_col, 4)

            left_scroll.setWidget(left_panel)

            left_col.addWidget(self._main_comments_box())
            left_col.addWidget(self._other_comments_box())
            left_col.addWidget(self._entity_false_match_box())
            left_col.addWidget(self._special_scenarios_box())
            left_col.addWidget(self._due_diligence_box())
            left_col.addWidget(self._digital_banking_box())
            left_col.addWidget(self._outreach_box())
            left_col.addStretch()

            right_col.addWidget(self._output_box(), 1)
            right_col.addWidget(self._history_box())

            bottom = QHBoxLayout()
            bottom.setSpacing(8)
            root_layout.addLayout(bottom)
            bottom.addStretch()

            self.generate_btn = QPushButton("Generate Comment")
            self.generate_btn.setFixedWidth(190)
            self.generate_btn.clicked.connect(self.generate_comment)
            self.copy_btn = QPushButton("Copy")
            self.copy_btn.setFixedWidth(120)
            self.copy_btn.clicked.connect(self.copy_output)
            self.restore_btn = QPushButton("Restore From History")
            self.restore_btn.setFixedWidth(180)
            self.restore_btn.clicked.connect(self.restore_history_item)
            self.clear_btn = QPushButton("Clear")
            self.clear_btn.setFixedWidth(120)
            self.clear_btn.clicked.connect(self.clear_form)
            bottom.addWidget(self.generate_btn)
            bottom.addWidget(self.copy_btn)
            bottom.addWidget(self.restore_btn)
            bottom.addWidget(self.clear_btn)

        def _case_status_box(self):
            box = DarkGroup("Case Status:")
            lay = QHBoxLayout(box)
            self.case_fpep = QRadioButton("FPEP")
            self.case_ppep = QRadioButton("PPEP")
            self.case_tpep = QRadioButton("TPEP")
            lay.addWidget(self.case_fpep)
            lay.addWidget(self.case_ppep)
            lay.addWidget(self.case_tpep)
            lay.addStretch()
            return box

        def _source_referral_box(self):
            box = DarkGroup("Source of referral:")
            lay = QHBoxLayout(box)
            self.ref_sdq = QRadioButton("SDQ")
            self.ref_ocmi = QRadioButton("OCMI")
            self.ref_rtra = QRadioButton("RTRA / PEP Level")
            lay.addWidget(self.ref_sdq)
            lay.addWidget(self.ref_ocmi)
            lay.addWidget(self.ref_rtra)
            lay.addStretch()
            return box

        def _open_search_box(self):
            box = DarkGroup("Open Search:")
            lay = QHBoxLayout(box)
            self.search_performed = QRadioButton("Performed")
            self.search_not = QRadioButton("Not performed")
            self.search_no_result = QRadioButton("Performed but no result")
            lay.addWidget(self.search_performed)
            lay.addWidget(self.search_not)
            lay.addWidget(self.search_no_result)
            lay.addStretch()
            return box

        def _main_comments_box(self):
            box = DarkGroup("Main comments:")
            lay = QGridLayout(box)
            lay.addWidget(QLabel("Unconfirmed TPEP:"), 0, 0)
            self.unconfirmed_tpep = QComboBox()
            self.unconfirmed_tpep.addItems([
                "",
                "True PEP – refer to PEP form. Clarification on customer's occupation needed - outreach required.",
                "True PEP – refer to PEP form. Clarification on customer's relationship with counterparties and purpose of MT are needed - outreach required.",
            ])
            lay.addWidget(self.unconfirmed_tpep, 0, 1, 1, 3)
            self.fpep_multi_entities = QCheckBox("More than 5 entities under FPE tab")
            lay.addWidget(self.fpep_multi_entities, 1, 0, 1, 2)
            lay.addWidget(QLabel("OOPA cases:"), 2, 0)
            self.oopa_case = QComboBox()
            self.oopa_case.addItems([
                "",
                "OOPA PEP/No Interview required/Recommended to approve.",
                "OOPA PEP/negative findings/Recommended to decline.",
                "OOPA PEP/ Interview required/New counterparty, amount increase, source of income, higher amounts, unusual pattern, as per specialist evaluation.",
            ])
            lay.addWidget(self.oopa_case, 2, 1, 1, 3)
            self.standard_false_pep = QCheckBox("Include standard false PEP main comment")
            lay.addWidget(self.standard_false_pep, 3, 0, 1, 2)
            return box

        def _other_comments_box(self):
            box = DarkGroup("Other comments:")
            lay = QGridLayout(box)
            self.former_pep = QCheckBox("Former PEP")
            lay.addWidget(self.former_pep, 0, 0)
            self.argentina_apn = QCheckBox("Argentina APN")
            lay.addWidget(self.argentina_apn, 1, 0)
            lay.addWidget(QLabel("PEP category:"), 1, 1)
            self.argentina_category = QLineEdit()
            lay.addWidget(self.argentina_category, 1, 2)
            self.mexico_exceptional = QCheckBox("Mexico exceptional handling")
            lay.addWidget(self.mexico_exceptional, 2, 0)
            self.mexico_variant = QComboBox()
            self.mexico_variant.addItems(["", "With email sent", "Without email sent"])
            lay.addWidget(self.mexico_variant, 2, 1)
            lay.addWidget(QLabel("Position:"), 2, 2)
            self.mexico_position = QLineEdit()
            lay.addWidget(self.mexico_position, 2, 3)
            lay.addWidget(QLabel("Email:"), 3, 0)
            self.mexico_email = QLineEdit()
            lay.addWidget(self.mexico_email, 3, 1, 1, 3)
            return box

        def _due_diligence_box(self):
            box = DarkGroup("Due Diligence / PPF provided:")
            lay = QGridLayout(box)
            self.dd_no = QRadioButton("No.")
            self.dd_yes_inconsistent = QRadioButton("Yes, but not specific and/or inconsistent.")
            self.idv_available = QCheckBox("IDV case available:")
            self.idv_text = QLineEdit()
            lay.addWidget(self.dd_no, 0, 0)
            lay.addWidget(self.dd_yes_inconsistent, 0, 1)
            lay.addWidget(self.idv_available, 1, 0)
            lay.addWidget(self.idv_text, 1, 1)
            return box

        def _digital_banking_box(self):
            box = DarkGroup("Digital Banking:")
            lay = QGridLayout(box)
            self.db_false_pep = QCheckBox("False PEP wording with FSC")
            self.db_cams_id = QCheckBox("ID verification in CAMS")
            self.db_japanese_verified = QCheckBox("Verified TrustDoc / no ID translation needed")
            lay.addWidget(self.db_false_pep, 0, 0, 1, 2)
            lay.addWidget(self.db_cams_id, 1, 0, 1, 2)
            lay.addWidget(self.db_japanese_verified, 2, 0, 1, 2)
            return box

        def _entity_false_match_box(self):
            box = DarkGroup("Entity false match:")
            lay = QGridLayout(box)
            lay.addWidget(QLabel("Entity:"), 0, 0)
            self.entity_text = QLineEdit()
            lay.addWidget(self.entity_text, 0, 1)
            self.enable_two_reasons = QCheckBox("Enable 2 reasons")
            self.false_matched = QCheckBox("False matched")
            lay.addWidget(self.enable_two_reasons, 0, 2)
            lay.addWidget(self.false_matched, 0, 3)
            self.middle_ranking_entity = QCheckBox("Middle ranking")
            lay.addWidget(self.middle_ranking_entity, 1, 0)
            self.false_reason_1 = QComboBox()
            self.false_reason_1.addItems([
                "",
                "Different name",
                "Different date of birth",
                "Different country",
                "No corroborating identifiers",
                "Different occupation",
                "Different entity type",
            ])
            lay.addWidget(self.false_reason_1, 1, 1)
            self.false_reason_2 = QComboBox()
            self.false_reason_2.addItems([
                "",
                "Different address",
                "No relation to subject",
                "Insufficient evidence",
                "Different beneficial owner",
                "Source information inconsistent",
                "Profile not matching",
            ])
            lay.addWidget(self.false_reason_2, 1, 2, 1, 2)
            return box

        def _outreach_box(self):
            box = DarkGroup("Outreach:")
            lay = QGridLayout(box)
            self.outreach_phone = QCheckBox("Phone call")
            self.outreach_email = QCheckBox("Email sent")
            lay.addWidget(self.outreach_phone, 0, 0)
            lay.addWidget(self.outreach_email, 0, 1)
            lay.addWidget(QLabel("Phone number:"), 1, 0)
            self.phone_text = QLineEdit()
            lay.addWidget(self.phone_text, 1, 1)
            lay.addWidget(QLabel("Email address:"), 1, 2)
            self.email_text = QLineEdit()
            lay.addWidget(self.email_text, 1, 3)
            lay.addWidget(QLabel("Date:"), 2, 0)
            self.date_text = QLineEdit()
            self.date_text.setPlaceholderText("4/7/2026")
            lay.addWidget(self.date_text, 2, 1)
            lay.addWidget(QLabel("Attempt:"), 2, 2)
            self.attempt_combo = QComboBox()
            self.attempt_combo.addItems(["", "1st attempt", "2nd attempt", "3rd attempt", "4th attempt", "Final attempt"])
            lay.addWidget(self.attempt_combo, 2, 3)
            lay.addWidget(QLabel("Documents requested:"), 3, 0)
            self.doc_id = QCheckBox("ID")
            self.doc_sof = QCheckBox("SOF")
            self.doc_poa = QCheckBox("POA")
            self.doc_pop = QCheckBox("POP")
            self.doc_pep = QCheckBox("PEP questionnaire")
            self.doc_fiscal = QCheckBox("Fiscal code")
            lay.addWidget(self.doc_id, 3, 1)
            lay.addWidget(self.doc_sof, 3, 2)
            lay.addWidget(self.doc_poa, 3, 3)
            lay.addWidget(self.doc_pop, 4, 1)
            lay.addWidget(self.doc_pep, 4, 2)
            lay.addWidget(self.doc_fiscal, 4, 3)
            lay.addWidget(QLabel("Case outcome:"), 5, 0)
            self.case_outcome = QComboBox()
            self.case_outcome.addItems([
                "",
                "Case pended till SLA.",
                "Case approved.",
                "Case declined.",
                "Awaiting customer response.",
                "RTRA block due to incomplete ECDD.",
            ])
            lay.addWidget(self.case_outcome, 5, 1, 1, 3)
            return box

        def _special_scenarios_box(self):
            box = DarkGroup("Special scenarios:")
            lay = QGridLayout(box)
            self.dup_case = QCheckBox("Duplicated case")
            self.dup_case_text = QLineEdit()
            self.mixed_profile = QCheckBox("Mixed profile")
            self.mixed_profile_text = QLineEdit()
            self.txn_not_paid = QCheckBox("Txn not paid to SDQ counterparty")
            self.rework_lvl1 = QCheckBox("Rework for level 1")
            self.test_case = QCheckBox("Test case")
            self.entity_no_longer = QCheckBox("Entity no longer available")
            self.created_cancelled = QCheckBox("Created in error (cancelled txn)")
            self.created_validation = QCheckBox("Created in error (txn validation failed)")
            self.created_existing = QCheckBox("Created in error (existing ECDD)")
            lay.addWidget(self.dup_case, 0, 0)
            lay.addWidget(self.dup_case_text, 0, 1)
            lay.addWidget(self.mixed_profile, 0, 2)
            lay.addWidget(self.mixed_profile_text, 0, 3)
            lay.addWidget(self.txn_not_paid, 1, 0, 1, 2)
            lay.addWidget(self.rework_lvl1, 1, 2)
            lay.addWidget(self.test_case, 1, 3)
            lay.addWidget(self.entity_no_longer, 1, 4)
            lay.addWidget(self.created_cancelled, 2, 0, 1, 2)
            lay.addWidget(self.created_validation, 2, 2, 1, 2)
            lay.addWidget(self.created_existing, 2, 4, 1, 2)
            return box

        def _output_box(self):
            box = DarkGroup("General comment:")
            box.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            lay = QVBoxLayout(box)
            lay.setContentsMargins(8, 14, 8, 8)
            self.output = QTextEdit()
            self.output.setPlaceholderText("Generated comment will appear here...")
            self.output.setMinimumHeight(0)
            lay.addWidget(self.output)
            return box

        def _history_box(self):
            box = DarkGroup("History (current session only):")
            box.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            lay = QVBoxLayout(box)
            lay.setContentsMargins(8, 14, 8, 8)
            self.history_list = QListWidget()
            self.history_list.setMinimumHeight(130)
            self.history_list.setMaximumHeight(160)
            self.history_list.itemDoubleClicked.connect(self.restore_history_item)
            lay.addWidget(self.history_list)
            return box

        def collect_state(self) -> CommentState:
            return CommentState(
                case_status="FPEP" if self.case_fpep.isChecked() else "PPEP" if self.case_ppep.isChecked() else "TPEP" if self.case_tpep.isChecked() else "",
                referral="SDQ" if self.ref_sdq.isChecked() else "OCMI" if self.ref_ocmi.isChecked() else "RTRA / PEP Level" if self.ref_rtra.isChecked() else "",
                open_search="Open search performed." if self.search_performed.isChecked() else "Open search not performed." if self.search_not.isChecked() else "Open search performed but no result found." if self.search_no_result.isChecked() else "",
                unconfirmed_tpep=self.unconfirmed_tpep.currentText().strip(),
                fpep_multi_entities=self.fpep_multi_entities.isChecked(),
                oopa_case=self.oopa_case.currentText().strip(),
                standard_false_pep=self.standard_false_pep.isChecked(),
                former_pep=self.former_pep.isChecked(),
                argentina_apn=self.argentina_apn.isChecked(),
                argentina_category=self.argentina_category.text(),
                mexico_exceptional=self.mexico_exceptional.isChecked(),
                mexico_variant=self.mexico_variant.currentText(),
                mexico_position=self.mexico_position.text(),
                mexico_email=self.mexico_email.text(),
                dd_value="Due diligence / PPF not provided." if self.dd_no.isChecked() else "Due diligence / PPF provided but not specific and/or inconsistent." if self.dd_yes_inconsistent.isChecked() else "",
                idv_available=self.idv_available.isChecked(),
                idv_text=self.idv_text.text(),
                db_false_pep=self.db_false_pep.isChecked(),
                db_cams_id=self.db_cams_id.isChecked(),
                db_japanese_verified=self.db_japanese_verified.isChecked(),
                entity_text=self.entity_text.text(),
                enable_two_reasons=self.enable_two_reasons.isChecked(),
                false_matched=self.false_matched.isChecked(),
                middle_ranking_entity=self.middle_ranking_entity.isChecked(),
                false_reason_1=self.false_reason_1.currentText(),
                false_reason_2=self.false_reason_2.currentText(),
                outreach_phone=self.outreach_phone.isChecked(),
                outreach_email=self.outreach_email.isChecked(),
                phone_text=self.phone_text.text(),
                email_text=self.email_text.text(),
                date_text=self.date_text.text(),
                attempt=self.attempt_combo.currentText(),
                doc_id=self.doc_id.isChecked(),
                doc_sof=self.doc_sof.isChecked(),
                doc_poa=self.doc_poa.isChecked(),
                doc_pop=self.doc_pop.isChecked(),
                doc_pep=self.doc_pep.isChecked(),
                doc_fiscal=self.doc_fiscal.isChecked(),
                case_outcome=self.case_outcome.currentText(),
                dup_case=self.dup_case.isChecked(),
                dup_case_text=self.dup_case_text.text(),
                mixed_profile=self.mixed_profile.isChecked(),
                mixed_profile_text=self.mixed_profile_text.text(),
                txn_not_paid=self.txn_not_paid.isChecked(),
                rework_lvl1=self.rework_lvl1.isChecked(),
                test_case=self.test_case.isChecked(),
                entity_no_longer=self.entity_no_longer.isChecked(),
                created_cancelled=self.created_cancelled.isChecked(),
                created_validation=self.created_validation.isChecked(),
                created_existing=self.created_existing.isChecked(),
            )

        def generate_comment(self):
            final_text = CommentGenerator.build(self.collect_state())
            self.output.setPlainText(final_text)
            self.add_history_item(final_text)

        def add_history_item(self, text: str):
            if not text.strip():
                return
            self.history_items.append(text)
            preview = text.replace("\n", " ")
            if len(preview) > 120:
                preview = preview[:117] + "..."
            self.history_list.addItem(preview)
            self.history_list.setCurrentRow(self.history_list.count() - 1)

        def restore_history_item(self):
            row = self.history_list.currentRow()
            if row < 0 or row >= len(self.history_items):
                QMessageBox.information(self, "History", "Select a history item first.")
                return
            self.output.setPlainText(self.history_items[row])

        def clear_history(self):
            self.history_items = []
            self.history_list.clear()

        def copy_output(self):
            text = self.output.toPlainText().strip()
            if not text:
                QMessageBox.information(self, "Copy", "There is no generated comment to copy.")
                return
            QGuiApplication.clipboard().setText(text)
            QMessageBox.information(self, "Copy", "Generated comment copied to clipboard.")

        def clear_form(self):
            for rb in self.findChildren(QRadioButton):
                rb.setAutoExclusive(False)
                rb.setChecked(False)
                rb.setAutoExclusive(True)
            for cb in self.findChildren(QCheckBox):
                cb.setChecked(False)
            for le in self.findChildren(QLineEdit):
                le.clear()
            for combo in self.findChildren(QComboBox):
                combo.setCurrentIndex(0)
            self.output.clear()

        def show_about(self):
            QMessageBox.information(
                self,
                "About",
                f"{APP_NAME} v{APP_VERSION}\n\nRuns with PySide6 when available. If GUI libraries are unavailable, the file falls back to a console mode.",
            )


class ConsoleCommentTool:
    def __init__(self):
        self.history_items: List[str] = []

    def run(self):
        print(f"{APP_NAME} v{APP_VERSION} (console fallback)")
        print("GUI libraries are unavailable in this environment.")
        print("Type 'sample' to generate a demo comment, 'blank' for an empty comment, 'history' to view session history, or 'quit' to exit.\n")

        while True:
            command = input("command> ").strip().lower()
            if command in {"quit", "exit", "q"}:
                print("Goodbye.")
                return
            if command == "history":
                self.show_history()
                continue
            if command == "blank":
                state = CommentState()
            elif command == "sample":
                state = CommentState(
                    case_status="TPEP",
                    referral="OCMI",
                    open_search="Open search performed.",
                    unconfirmed_tpep="True PEP – refer to PEP form. Clarification on customer's occupation needed - outreach required.",
                    outreach_phone=True,
                    outreach_email=True,
                    phone_text="+370123456",
                    email_text="email@abc.com",
                    date_text="4/7/2026",
                    attempt="1st attempt",
                    doc_pep=True,
                    case_outcome="Case pended till SLA.",
                )
            else:
                print("Unknown command. Use: sample, blank, history, quit\n")
                continue

            output = CommentGenerator.build(state)
            self.history_items.append(output)
            print("\n--- Generated comment ---")
            print(output)
            print("-------------------------\n")

    def show_history(self):
        if not self.history_items:
            print("No history in this session.\n")
            return
        print("Session history:")
        for index, item in enumerate(self.history_items, start=1):
            preview = item.replace("\n", " ")
            if len(preview) > 120:
                preview = preview[:117] + "..."
            print(f"{index}. {preview}")
        print()


def main(argv: Sequence[str] | None = None):
    argv = list(sys.argv if argv is None else argv)
    if "--test" in argv:
        run_tests()
        print("All tests passed.")
        return

    if PYSIDE6_AVAILABLE:
        if sys.platform.startswith("win"):
            try:
                ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("sdk9.commenttool")
            except (AttributeError, OSError):
                pass
        app = QApplication(argv)
        icon_path = Path(resource_path("assets", "comment_tool.ico"))
        if icon_path.exists():
            app.setWindowIcon(QIcon(str(icon_path)))
        window = CommentToolWindow()
        window.show()
        sys.exit(app.exec())
    else:
        ConsoleCommentTool().run()


if __name__ == "__main__":
    main()
