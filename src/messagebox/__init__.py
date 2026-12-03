"""
Windows MessageBox Function
---------------------------

Displays a Windows native modal dialog box that contains a system icon, a set
of buttons, and a brief application-specific message, such as status or error
information. The message box returns an integer value that indicates which
button the user clicked.

A `ctypes` wrapper of the [MessageBoxW]
(https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-messageboxw)
function (winuser.h) in the Win32 API of Windows. No third party dependencies
are needed.

Copyright (c) 2026 Waylan Limberg.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
this list of conditions and the following disclaimer in the documentation
and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its contributors
may be used to endorse or promote products derived from this software without
specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
POSSIBILITY OF SUCH DAMAGE.
"""

from ctypes import c_int, WINFUNCTYPE, windll
from ctypes.wintypes import HWND, LPCWSTR, UINT

__all__ = [
    'MessageBox', 'IDABORT', 'IDCANCEL', 'IDCLOSE', 'IDCONTINUE', 'IDHELP',
    'IDIGNORE', 'IDNO', 'IDOK', 'IDRETRY', 'IDTRYAGAIN', 'IDYES',
    'MB_ABORTRETRYIGNORE', 'MB_APPLMODAL', 'MB_CANCELTRYCONTINUE',
    'MB_DEFAULT_DESKTOP_ONLY', 'MB_DEFBUTTON1', 'MB_DEFBUTTON2',
    'MB_DEFBUTTON3', 'MB_DEFBUTTON4', 'MB_DEFMASK', 'MB_HELP',
    'MB_ICONASTERISK', 'MB_ICONERROR', 'MB_ICONEXCLAMATION', 'MB_ICONHAND',
    'MB_ICONINFORMATION', 'MB_ICONMASK', 'MB_ICONQUESTION', 'MB_ICONSTOP',
    'MB_ICONWARNING', 'MB_MISCMASK', 'MB_MODEMASK', 'MB_NOFOCUS', 'MB_OK',
    'MB_OKCANCEL', 'MB_RETRYCANCEL', 'MB_RIGHT', 'MB_RTLREADING',
    'MB_SERVICE_NOTIFICATION', 'MB_SETFOREGROUND', 'MB_SYSTEMMODAL',
    'MB_TASKMODAL', 'MB_TOPMOST', 'MB_TYPEMASK', 'MB_USERICON', 'MB_YESNO', 'MB_YESNOCANCEL'
]

# To indicate the buttons displayed in the message box, specify one of the following values.
# ==========================================================================================

# The message box contains three push buttons: Abort, Retry, and Ignore.
MB_ABORTRETRYIGNORE = 2

# The message box contains three push buttons: Cancel, Try Again, Continue. 
# Use this message box type instead of MB_ABORTRETRYIGNORE.
MB_CANCELTRYCONTINUE = 6

# Adds a Help button to the message box. When the user clicks the Help 
# button or presses F1, the system sends a WM_HELP message to the owner.
MB_HELP = 16384

# The message box contains one push button: OK. This is the default.
MB_OK = 0

# The message box contains two push buttons: OK and Cancel.
MB_OKCANCEL = 1

# The message box contains two push buttons: Retry and Cancel.
MB_RETRYCANCEL = 5

# The message box contains two push buttons: Yes and No.
MB_YESNO = 4

# The message box contains three push buttons: Yes, No, and Cancel.
MB_YESNOCANCEL = 3

# To display an icon in the message box, specify one of the following values.
# ===========================================================================

# An exclamation-point icon appears in the message box.
MB_ICONEXCLAMATION = 48
MB_ICONWARNING = MB_ICONEXCLAMATION

# An icon consisting of a lowercase letter i in a circle appears in the message box.
MB_ICONASTERISK = 64
MB_ICONINFORMATION = MB_ICONASTERISK

# A question-mark icon appears in the message box. Not recommended.
MB_ICONQUESTION = 32

# A stop-sign icon appears in the message box.
MB_ICONHAND = 16
MB_ICONSTOP = MB_ICONHAND
MB_ICONERROR = MB_ICONHAND

# To indicate the default button, specify one of the following values.
# ====================================================================

# The first button is the default button. MB_DEFBUTTON1 is the default unless 
# MB_DEFBUTTON2, MB_DEFBUTTON3, or MB_DEFBUTTON4 is specified.
MB_DEFBUTTON1 = 0

# The second button is the default button.
MB_DEFBUTTON2 = 256

# The third button is the default button.
MB_DEFBUTTON3 = 512

# The fourth button is the default button.
MB_DEFBUTTON4 = 768

# To indicate the modality of the dialog box, specify one of the following values.
# ================================================================================

# The user must respond to the message box before continuing work in the window
# identified by the hWnd parameter. However, the user can move to the windows of
# other threads and work in those windows.
#
# MB_APPLMODAL is the default if neither MB_SYSTEMMODAL nor MB_TASKMODAL is specified.
MB_APPLMODAL = 0

# Same as MB_APPLMODAL except that the message box has the WS_EX_TOPMOST style. Use
# system-modal message boxes to notify the user of serious, potentially damaging
# errors that require immediate attention (for example, running out of memory). This
# flag has no effect on the user's ability to interact with windows other than those
# associated with hWnd.
MB_SYSTEMMODAL = 4096

# Same as MB_APPLMODAL except that all the top-level windows belonging to the current
# thread are disabled if the hWnd parameter is NULL. Use this flag when the calling
# application or library does not have a window handle available but still needs to
# prevent input to other windows in the calling thread without suspending other threads.
MB_TASKMODAL = 8192

# To specify other options, use one or more of the following values.
# ==================================================================

# Same as desktop of the interactive window station. If the current input desktop is
# not the default desktop, MessageBox does not return until the user switches to the
# default desktop.
MB_DEFAULT_DESKTOP_ONLY = 131072

# The text is right-justified.
MB_RIGHT = 524288

# Displays message and caption text using right-to-left reading order on Hebrew and Arabic systems.
MB_RTLREADING = 1048576

# The message box becomes the foreground window.
MB_SETFOREGROUND = 65536

# The message box is created with the WS_EX_TOPMOST window style.
MB_TOPMOST = 262144

# The caller is a service notifying the user of an event. The function displays a
# message box on the current active desktop, even if there is no user logged on to
# the computer. Terminal Services: If the calling thread has an impersonation token,
# the function directs the message box to the session specified in the impersonation
# token.
#
# If this flag is set, the hWnd parameter must be NULL. This is so that the message
# box can appear on a desktop other than the desktop corresponding to the hWnd.
#
# For information on security considerations in regard to using this flag, see
# Interactive Services. In particular, be aware that this flag can produce interactive
# content on a locked desktop and should therefore be used for only a very limited set
# of scenarios, such as resource exhaustion.
MB_SERVICE_NOTIFICATION = 2097152

# Undocumented flags.
# ===================

MB_NOFOCUS = 32768
MB_TYPEMASK = 15
MB_USERICON = 128
MB_ICONMASK = 240
MB_DEFMASK = 3840
MB_MODEMASK = 12288
MB_MISCMASK = 49152

# Return Values
# =============

IDOK = 1
IDCANCEL = 2
IDABORT = 3
IDRETRY = 4
IDIGNORE = 5
IDYES = 6
IDNO = 7
IDCLOSE = 8
IDHELP = 9
IDTRYAGAIN = 10
IDCONTINUE = 11

prototype = WINFUNCTYPE(c_int, HWND, LPCWSTR, LPCWSTR, UINT)
paramflags = (1, "hwnd", None), (1, "text", ""), (1, "caption", None), (1, "flags", MB_OK)
MessageBox = prototype(("MessageBoxW", windll.user32), paramflags)
