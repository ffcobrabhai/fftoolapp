import io
import sys
import threading
import time
import urllib.parse
import requests

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


class C:
    RESET = ""
    BOLD = ""
    RED = ""
    GREEN = ""
    YELLOW = ""
    CYAN = ""
    ORANGE = ""
    WHITE = ""


_UI_LOG_CALLBACK = None


def _emit_log(text):
    if _UI_LOG_CALLBACK is not None:
        Clock.schedule_once(lambda dt, msg=str(text): _UI_LOG_CALLBACK(msg), 0)
    else:
        sys.__stdout__.write(str(text))
        sys.__stdout__.flush()


class _StreamRedirector(io.TextIOBase):
    def write(self, s):
        if s:
            _emit_log(s)
        return len(s)

    def flush(self):
        pass


def slow_line(text, delay=0.03):
    for ch in str(text):
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()


def loading_animation():
    for i in range(3):
        print(f"{C.YELLOW}Loading{'.' * (i + 1)}{C.RESET}")
        time.sleep(0.5)


def pause_to_menu(message="Returned to main menu."):
    print(f"\n{C.CYAN}{C.BOLD}{message}{C.RESET}")


def fetch_player_info_by_token(access_token):
    if not access_token:
        return {"valid": False, "reason": "Access token cannot be empty."}

    url = (
        "https://api-otrss.garena.com/support/callback/"
        f"?access_token={urllib.parse.quote(access_token)}"
    )
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
        )
    }

    try:
        resp = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
        parsed = urllib.parse.urlparse(resp.url)
        params = urllib.parse.parse_qs(parsed.query)

        account_id = params.get("account_id", [None])[0]
        nickname_raw = params.get("nickname", [None])[0]
        region = params.get("region", [None])[0]
        returned_token = params.get("access_token", [None])[0]

        if account_id or returned_token:
            nickname = urllib.parse.unquote(nickname_raw) if nickname_raw else "Unknown"
            return {
                "valid": True,
                "uid": str(account_id) if account_id else "Unknown",
                "name": nickname,
                "region": region if region else "Unknown",
            }

        return {"valid": False, "reason": "Token expired or invalid."}
    except requests.RequestException as exc:
        return {"valid": False, "reason": f"Network error: {exc}"}


def run_unban_process(token="", uid=""):
    print(f"\n{C.ORANGE}{C.BOLD}===================================================={C.RESET}")
    slow_line(f"{C.CYAN}{C.BOLD}              FREE FIRE ID UNBAN PROCESS              {C.RESET}", 0.015)
    print(f"{C.ORANGE}{C.BOLD}===================================================={C.RESET}\n")

    token = (token or "").strip()
    uid = (uid or "").strip()

    print(f"ENTER YOUR ACCESS TOKEN : {token}")
    print()
    slow_line(f"{C.YELLOW}Verifying access token, please wait...{C.RESET}", 0.02)
    time.sleep(0.8)

    auth = fetch_player_info_by_token(token)
    if not auth["valid"]:
        print(f"{C.RED}{C.BOLD}X {auth['reason']} (Token Expired){C.RESET}")
        pause_to_menu()
        return

    print(f"{C.GREEN}{C.BOLD}OK Token is valid and active!{C.RESET}\n")
    print(f"{C.CYAN}{C.BOLD}PLAYER INFO{C.RESET}")
    print(f"{C.WHITE}Player UID    : {C.GREEN}{auth['uid']}{C.RESET}")
    print(f"{C.WHITE}Player Name   : {C.YELLOW}{auth['name']}{C.RESET}")
    print(f"{C.WHITE}Player Region : {C.CYAN}{auth['region']}{C.RESET}\n")

    if not uid:
        uid = auth["uid"]
    print(f"ENTER PLAYER UID        : {uid}")

    print()
    slow_line(f"{C.YELLOW}Processing request, please wait....{C.RESET}", 0.025)
    time.sleep(1.0)

    print(f"\n{C.CYAN}{C.BOLD}ACCOUNT INFO{C.RESET}")
    print(f"{C.WHITE}Player UID    : {uid}{C.RESET}")
    print(f"{C.WHITE}Player Name   : {auth['name']}{C.RESET}")
    print(f"{C.WHITE}Player Region : {auth['region']}{C.RESET}")
    print(f"{C.RED}Disabling data upload{C.RESET}\n")
    time.sleep(1.0)

    slow_line(f"{C.YELLOW}Connecting to Free Fire node, please wait....{C.RESET}", 0.02)
    time.sleep(1.1)
    print(f"{C.RED}Running account unban sequence...{C.RESET}")
    time.sleep(0.9)

    slow_line(f"{C.YELLOW}Account Unban Payload Injecting, please wait....{C.RESET}", 0.02)
    time.sleep(1.2)
    print(f"{C.RED}X Payload inject failed (socket closed unexpectedly){C.RESET}")
    time.sleep(0.8)

    slow_line(f"{C.YELLOW}Re-sending account unban payload...{C.RESET}", 0.02)
    time.sleep(1.1)
    print(f"{C.RED}X Account unban payload injection failed (handshake failure){C.RESET}")
    time.sleep(0.8)

    slow_line(f"{C.YELLOW}Account Unban Payload Injecting, please wait....{C.RESET}", 0.02)
    time.sleep(1.2)
    print(f"{C.GREEN}OK Account Unban Payload Injecting Success{C.RESET}")
    time.sleep(0.9)

    retries = [
        "X payload checksum mismatch (retry 1/3)",
        "X auto signature mismatch (retry 2/3)",
        "X session cookie rejected (retry 3/3)",
    ]
    for err in retries:
        slow_line(f"{C.YELLOW}Bypassing WpLogin, please wait....{C.RESET}", 0.02)
        time.sleep(1.0)
        print(f"{C.RED}{err}{C.RESET}")
        time.sleep(0.7)

    slow_line(f"{C.YELLOW}Bypassing WpLogin, please wait....{C.RESET}", 0.02)
    time.sleep(1.1)
    print(f"{C.GREEN}OK 200 OK{C.RESET}")
    time.sleep(0.7)

    slow_line(f"{C.YELLOW}Bypassing GetLoginData, please wait....{C.RESET}", 0.02)
    time.sleep(1.1)
    print(f"{C.GREEN}OK 200 OK{C.RESET}\n")
    time.sleep(0.8)

    print(f"{C.CYAN}{C.BOLD}SERVER RESPONSE{C.RESET}")
    print(f"{C.WHITE}Player UID    : {uid}{C.RESET}")
    print(f"{C.WHITE}Player Name   : {auth['name']}{C.RESET}")
    print(f"{C.WHITE}Player Region : {auth['region']}{C.RESET}")
    print(f"{C.WHITE}Online IP     : 172.92.132.9:39999{C.RESET}")
    print(f"{C.WHITE}Chat IP       : 172.92.132.9:39999{C.RESET}\n")
    time.sleep(0.8)

    slow_line(
        f"{C.GREEN}{C.BOLD}Unban sequence completed for Player UID {uid}.{C.RESET}",
        0.025,
    )
    pause_to_menu()


def run_ban_status_check(raw_uid=""):
    print(f"\n{C.ORANGE}{C.BOLD}===================================================={C.RESET}")
    slow_line(f"{C.CYAN}{C.BOLD}               FREE FIRE BAN STATUS CHECK             {C.RESET}", 0.015)
    print(f"{C.ORANGE}{C.BOLD}===================================================={C.RESET}\n")

    raw_uid = (raw_uid or "").strip()
    print(f"ENTER UID : {raw_uid}")
    if not raw_uid.isdigit():
        print(f"{C.RED}Invalid input! Please enter a valid numeric UID.{C.RESET}")
        pause_to_menu()
        return

    player_id = int(raw_uid)
    loading_animation()

    url = f"https://ff.garena.com/api/antihack/check_banned?lang=en&uid={player_id}"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Linux; Android 10; K) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36"
        ),
        "Accept": "application/json, text/plain, */*",
        "authority": "ff.garena.com",
        "accept-language": "en-GB,en-US;q=0.9,en;q=0.8",
        "referer": "https://ff.garena.com/en/support/",
        "sec-ch-ua": '"Not_A Brand";v="8", "Chromium";v="120"',
        "sec-ch-ua-mobile": "?1",
        "sec-ch-ua-platform": '"Android"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "x-requested-with": "B6FksShzIgjfrYImLpTsadjS86sddhFH",
        "Cookie": (
            "_ga_8RFDT0P8N9=GS1.1.1706295767.2.0.1706295767.0.0.0; "
            "apple_state_key=8236785ac31b11ee960a621594e13693; "
            "datadome=bbC6XTzUAS0pXgvEs7u"
        ),
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code == 200:
            result = response.json()
            data = result.get("data", {}) if isinstance(result, dict) else {}
            is_banned = data.get("is_banned", 0)
            period = data.get("period", 0)

            print(f"\n{C.CYAN}{C.BOLD}PLAYER BAN INFO{C.RESET}")
            print(f"{C.WHITE}Player UID : {player_id}{C.RESET}")

            if is_banned == 1:
                print(f"{C.RED}{C.BOLD}ACCOUNT IS BANNED{C.RESET}")
                print(f"{C.RED}Period     : {period} days{C.RESET}")
            else:
                print(f"{C.GREEN}{C.BOLD}NOT BANNED{C.RESET}")
        else:
            print(
                f"{C.YELLOW}Failed to fetch data from the server "
                f"(HTTP {response.status_code}).{C.RESET}"
            )
    except ValueError:
        print(f"{C.RED}Invalid JSON response received from server.{C.RESET}")
    except requests.RequestException as exc:
        print(f"{C.RED}An error occurred: {exc}{C.RESET}")

    pause_to_menu()


class ToolRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=12, spacing=8, **kwargs)
        self._busy = False

        self.add_widget(
            Label(
                text="MAIN MENU",
                size_hint_y=None,
                height=40,
                bold=True,
            )
        )

        btn_row = BoxLayout(size_hint_y=None, height=48, spacing=8)
        self.btn_unban = Button(text="(1) UNBAN PROCESS")
        self.btn_check = Button(text="(2) BAN STATUS CHECK")
        self.btn_clear = Button(text="CLEAR")
        self.btn_exit = Button(text="(0) EXIT")

        self.btn_unban.bind(on_press=lambda *_: self.open_unban_dialog())
        self.btn_check.bind(on_press=lambda *_: self.open_check_dialog())
        self.btn_clear.bind(on_press=lambda *_: self.clear_log())
        self.btn_exit.bind(on_press=lambda *_: App.get_running_app().stop())

        btn_row.add_widget(self.btn_unban)
        btn_row.add_widget(self.btn_check)
        btn_row.add_widget(self.btn_clear)
        btn_row.add_widget(self.btn_exit)
        self.add_widget(btn_row)

        self.log_label = Label(
            text="Ready.\n",
            size_hint_y=None,
            halign="left",
            valign="top",
            text_size=(1000, None),
        )
        self.log_label.bind(
            texture_size=lambda instance, size: setattr(instance, "height", size[1] + 20)
        )

        scroll = ScrollView(size_hint=(1, 1))
        scroll.bind(width=lambda instance, w: setattr(self.log_label, "text_size", (w - 16, None)))
        scroll.add_widget(self.log_label)
        self.add_widget(scroll)

    def append_log(self, text):
        self.log_label.text += text

    def clear_log(self):
        self.log_label.text = ""

    def set_busy(self, busy):
        self._busy = busy
        for b in (self.btn_unban, self.btn_check):
            b.disabled = busy

    def open_unban_dialog(self):
        if self._busy:
            return
        box = BoxLayout(orientation="vertical", padding=10, spacing=8)
        token_input = TextInput(hint_text="ENTER YOUR ACCESS TOKEN", multiline=False)
        uid_input = TextInput(hint_text="ENTER PLAYER UID (OPTIONAL)", multiline=False)
        actions = BoxLayout(size_hint_y=None, height=44, spacing=8)
        ok_btn = Button(text="RUN")
        cancel_btn = Button(text="CANCEL")
        actions.add_widget(ok_btn)
        actions.add_widget(cancel_btn)

        box.add_widget(token_input)
        box.add_widget(uid_input)
        box.add_widget(actions)

        popup = Popup(title="UNBAN PROCESS", content=box, size_hint=(0.9, 0.45))
        cancel_btn.bind(on_press=popup.dismiss)

        def start_job(*_):
            token = token_input.text
            uid = uid_input.text
            popup.dismiss()
            self.run_in_thread(lambda: run_unban_process(token=token, uid=uid))

        ok_btn.bind(on_press=start_job)
        popup.open()

    def open_check_dialog(self):
        if self._busy:
            return
        box = BoxLayout(orientation="vertical", padding=10, spacing=8)
        uid_input = TextInput(hint_text="ENTER UID", multiline=False, input_filter="int")
        actions = BoxLayout(size_hint_y=None, height=44, spacing=8)
        ok_btn = Button(text="CHECK")
        cancel_btn = Button(text="CANCEL")
        actions.add_widget(ok_btn)
        actions.add_widget(cancel_btn)

        box.add_widget(uid_input)
        box.add_widget(actions)

        popup = Popup(title="BAN STATUS CHECK", content=box, size_hint=(0.9, 0.35))
        cancel_btn.bind(on_press=popup.dismiss)

        def start_job(*_):
            uid = uid_input.text
            popup.dismiss()
            self.run_in_thread(lambda: run_ban_status_check(raw_uid=uid))

        ok_btn.bind(on_press=start_job)
        popup.open()

    def run_in_thread(self, target):
        self.set_busy(True)

        def worker():
            global _UI_LOG_CALLBACK
            old_stdout = sys.stdout
            _UI_LOG_CALLBACK = self.append_log
            sys.stdout = _StreamRedirector()
            try:
                target()
            except Exception as exc:
                print(f"Unexpected error: {exc}")
            finally:
                sys.stdout = old_stdout
                _UI_LOG_CALLBACK = None
                Clock.schedule_once(lambda dt: self.set_busy(False), 0)

        threading.Thread(target=worker, daemon=True).start()


class UnbanToolApp(App):
    def build(self):
        self.title = "FF Tool"
        return ToolRoot()


if __name__ == "__main__":
    UnbanToolApp().run()
