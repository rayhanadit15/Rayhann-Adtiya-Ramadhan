from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

from savings import calculate_savings, format_rupiah, parse_amount


class SavingsCalculatorApp(App):
    title = "Target Tabungan"

    def build(self):
        Window.clearcolor = (0.95, 0.97, 0.96, 1)

        page = BoxLayout(
            orientation="vertical",
            padding=(dp(22), dp(24)),
            spacing=dp(14),
            size_hint_y=None,
        )
        page.bind(minimum_height=page.setter("height"))

        page.add_widget(
            Label(
                text="[b]Target Tabungan[/b]",
                markup=True,
                color=(0.08, 0.29, 0.22, 1),
                font_size=sp(28),
                size_hint_y=None,
                height=dp(44),
            )
        )
        page.add_widget(
            Label(
                text="Rencanakan tabungan harian dan bulananmu.",
                color=(0.30, 0.37, 0.34, 1),
                font_size=sp(14),
                size_hint_y=None,
                height=dp(28),
            )
        )

        self.target_input = self._add_field(
            page, "Target tabungan (Rp)", "Contoh: 5000000"
        )
        self.current_input = self._add_field(
            page, "Tabungan saat ini (Rp)", "0", initial="0"
        )
        self.months_input = self._add_field(
            page, "Jangka waktu (bulan)", "Contoh: 6"
        )

        calculate_button = Button(
            text="Hitung Target",
            size_hint_y=None,
            height=dp(52),
            font_size=sp(17),
            bold=True,
            background_normal="",
            background_color=(0.10, 0.48, 0.34, 1),
            color=(1, 1, 1, 1),
        )
        calculate_button.bind(on_release=self.calculate)
        page.add_widget(calculate_button)

        self.result_label = Label(
            text="Hasil perhitungan akan muncul di sini.",
            color=(0.12, 0.25, 0.20, 1),
            font_size=sp(16),
            halign="left",
            valign="middle",
            text_size=(Window.width - dp(56), None),
            size_hint_y=None,
            height=dp(168),
        )
        page.add_widget(self.result_label)
        page.add_widget(
            Label(
                text="Perkiraan memakai 30 hari per bulan. Setoran dibulatkan "
                "ke atas agar target tercapai.",
                color=(0.38, 0.43, 0.40, 1),
                font_size=sp(12),
                halign="left",
                valign="top",
                text_size=(Window.width - dp(56), None),
                size_hint_y=None,
                height=dp(44),
            )
        )

        scroll = ScrollView(do_scroll_x=False)
        scroll.add_widget(page)
        return scroll

    @staticmethod
    def _add_field(page, label_text, hint_text, initial=""):
        page.add_widget(
            Label(
                text=label_text,
                color=(0.12, 0.25, 0.20, 1),
                font_size=sp(14),
                halign="left",
                valign="middle",
                text_size=(Window.width - dp(56), None),
                size_hint_y=None,
                height=dp(26),
            )
        )
        field = TextInput(
            text=initial,
            hint_text=hint_text,
            multiline=False,
            input_filter="int",
            input_type="number",
            size_hint_y=None,
            height=dp(50),
            padding=(dp(12), dp(12)),
            font_size=sp(16),
            background_normal="",
            background_active="",
            background_color=(1, 1, 1, 1),
            foreground_color=(0.12, 0.20, 0.16, 1),
            hint_text_color=(0.55, 0.60, 0.57, 1),
            cursor_color=(0.10, 0.48, 0.34, 1),
        )
        page.add_widget(field)
        return field

    def calculate(self, _button):
        try:
            target = parse_amount(self.target_input.text)
            current = parse_amount(self.current_input.text or "0")
            months_text = self.months_input.text.strip()
            if not months_text.isdigit():
                raise ValueError("Jangka waktu harus berupa angka bulan.")

            plan = calculate_savings(target, current, int(months_text))
        except ValueError as error:
            self.result_label.text = str(error)
            self.result_label.color = (0.72, 0.16, 0.14, 1)
            return

        self.result_label.color = (0.12, 0.25, 0.20, 1)
        self.result_label.text = (
            f"Sisa target: {format_rupiah(plan.remaining)}\n"
            f"Setoran harian: {format_rupiah(plan.daily)} / hari\n"
            f"Setoran bulanan: {format_rupiah(plan.monthly)} / bulan\n"
            f"Jangka waktu: {plan.months} bulan ({plan.days} hari)"
        )


if __name__ == "__main__":
    SavingsCalculatorApp().run()
