# Windows MessageBox Function

Displays a Windows native modal dialog box that contains a system icon, a set
of buttons, and a brief application-specific message, such as status or error
information. The message box returns an integer value that indicates which
button the user clicked.

A `ctypes` wrapper of the [MessageBoxW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-messageboxw)
function (winuser.h) in the Win32 API of Windows. No third party dependencies
are needed.

## Syntax

```
MessageBox(
    hwnd: None | int = None,
    text: str = "",
    caption: None | str = None,
    flags: int = MB_OK,
) -> int
```

### Parameters:

`hwnd`:
:   A handle to the owner window of the message box to be created. If this
    parameter is `None`, the message box has no owner window.

`text`:
:   The message to be displayed. If the string consists of more than one line,
    you can separate the lines using a carriage return and/or linefeed
    character between each line.

    Adding two right-to-left marks (RLMs), represented by Unicode formatting
    character U+200F, in the beginning of a MessageBox display string is
    interpreted by the MessageBox rendering engine so as to cause the reading
    order of the MessageBox to be rendered as right-to-left (RTL).

`caption`:
:   The dialog box title. If this parameter is `None`, the default title is
    `Error`.

`flags`:
:   The contents and behavior of the dialog box. This parameter can be a
    combination of flags from the following groups of flags.

To indicate the buttons displayed in the message box, specify one of the
following values.

| Flag | Description |
| ---- | ----------- |
| `MB_ABORTRETRYIGNORE` | The message box contains three push buttons: **Abort**, **Retry**, and **Ignore**. |
| `MB_CANCELTRYCONTINUE` | The message box contains three push buttons: **Cancel**, **Try Again**, **Continue**. Use this message box type instead of `MB_ABORTRETRYIGNORE`. |
| `MB_HELP` | Adds a Help button to the message box. When the user clicks the Help button or presses F1, the system sends a [WM_HELP](https://learn.microsoft.com/en-us/windows/desktop/shell/wm-help) message to the owner. |
| `MB_OK` | The message box contains one push button: **OK**. This is the default. |
| `MB_OKCANCEL` | The message box contains two push buttons: **OK** and **Cancel**. |
| `MB_RETRYCANCEL` | The message box contains two push buttons: **Retry** and **Cancel**. |
| `MB_YESNO` | The message box contains two push buttons: **Yes** and **No**. |
| `MB_YESNOCANCEL` | The message box contains three push buttons: **Yes**, **No**, and **Cancel**. |

To display an icon in the message box, specify one of the following values.

| Flag | Icon | Description |
| ---- | ---- | ----------- |
| `MB_ICONEXCLAMATION` | ![Icon for MB_ICONEXCLAMATION and MB_ICONWARNING](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconexclamation.png) | An exclamation-point icon appears in the message box. |
| `MB_ICONWARNING` | ![Icon for MB_ICONEXCLAMATION and MB_ICONWARNING](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconexclamation.png) | An exclamation-point icon appears in the message box. |
| `MB_ICONINFORMATION` | ![Icon for MB_ICONASTERISK and MB_ICONINFORMATION](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconasterisk.png) | An icon consisting of a lowercase letter i in a circle appears in the message box. |
| `MB_ICONASTERISK` | ![Icon for MB_ICONASTERISK and MB_ICONINFORMATION](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconasterisk.png) | An icon consisting of a lowercase letter i in a circle appears in the message box. |
| `MB_ICONQUESTION` | ![Icon for MB_ICONQUESTION](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconquestion.png) | A question-mark icon appears in the message box. The question-mark message icon is no longer recommended because it does not clearly represent a specific type of message and because the phrasing of a message as a question could apply to any message type. In addition, users can confuse the message symbol question mark with Help information. Therefore, do not use this question mark message symbol in your message boxes. The system continues to support its inclusion only for backward compatibility. |
| `MB_ICONSTOP` | ![Icon for MB_ICONHAND, MB_ICONSTOP, and MB_ICONERROR](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconhand.png) | A stop-sign icon appears in the message box. |
| `MB_ICONERROR` | ![Icon for MB_ICONHAND, MB_ICONSTOP, and MB_ICONERROR](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconhand.png) | A stop-sign icon appears in the message box. |
| `MB_ICONHAND` | ![Icon for MB_ICONHAND, MB_ICONSTOP, and MB_ICONERROR](https://learn.microsoft.com/en-us/windows/win32/api/winuser/images/mb_iconhand.png) | A stop-sign icon appears in the message box. |

To indicate the default button, specify one of the following values.

| Flag | Description |
| ---- | ----------- |
| `MB_DEFBUTTON1` | The first button is the default button. `MB_DEFBUTTON1` is the default unless `MB_DEFBUTTON2`, `MB_DEFBUTTON3`, or `MB_DEFBUTTON4` is specified. |
| `MB_DEFBUTTON2` | The second button is the default button. |
| `MB_DEFBUTTON3` | The third button is the default button. |
| `MB_DEFBUTTON4` | The fourth button is the default button. |

To indicate the modality of the dialog box, specify one of the following values.

| Flag | Description |
| ---- | ----------- |
| `MB_APPLMODAL` | The user must respond to the message box before continuing work in the window identified by the `hwnd` parameter. However, the user can move to the windows of other threads and work in those windows. Depending on the hierarchy of windows in the application, the user may be able to move to other windows within the thread. All child windows of the parent of the message box are automatically disabled, but pop-up windows are not.
`MB_APPLMODAL` is the default if neither `MB_SYSTEMMODAL` nor `MB_TASKMODAL` is specified. |
| `MB_SYSTEMMODA`L | Same as `MB_APPLMODAL` except that the message box has the `WS_EX_TOPMOST` style. Use system-modal message boxes to notify the user of serious, potentially damaging errors that require immediate attention (for example, running out of memory). This flag has no effect on the user's ability to interact with windows other than those associated with hWnd. |
| `MB_TASKMODAL` | Same as `MB_APPLMODAL` except that all the top-level windows belonging to the current thread are disabled if the `hwnd` parameter is `None`. Use this flag when the calling application or library does not have a window handle available but still needs to prevent input to other windows in the calling thread without suspending other threads. |

To specify other options, use one or more of the following values.

| Flag | Description |
| ---- | ----------- |
| `MB_DEFAULT_DESKTOP_ONLY` | Same as desktop of the interactive window station. For more information, see [Window Stations](https://learn.microsoft.com/en-us/windows/desktop/winstation/window-stations). If the current input desktop is not the default desktop, `MessageBox` does not return until the user switches to the default desktop. |
| `MB_RIGHT` | The text is right-justified. |
| `MB_RTLREADING` | Displays message and caption text using right-to-left reading order on Hebrew and Arabic systems. |
| `MB_SETFOREGROUND` | The message box becomes the foreground window. Internally, the system calls the [SetForegroundWindow](https://learn.microsoft.com/en-us/windows/desktop/api/winuser/nf-winuser-setforegroundwindow) function for the message box. |
| `MB_TOPMOST` | The message box is created with the WS_EX_TOPMOST window style. |
| `MB_SERVICE_NOTIFICATION` | The caller is a service notifying the user of an event. The function displays a message box on the current active desktop, even if there is no user logged on to the computer. **Terminal Services**: If the calling thread has an impersonation token, the function directs the message box to the session specified in the impersonation token. If this flag is set, the `hwnd` parameter must be `None`. This is so that the message box can appear on a desktop other than the desktop corresponding to the `hwnd`. For information on security considerations in regard to using this flag, see [Interactive Services](https://learn.microsoft.com/en-us/windows/desktop/Services/interactive-services). In particular, be aware that this flag can produce interactive content on a locked desktop and should therefore be used for only a very limited set of scenarios, such as resource exhaustion. |

### Returns: `integer`

If a message box has a **Cancel** button, the function returns the `IDCANCEL`
value if either the ESC key is pressed or the **Cancel** button is selected.
If the message box has no **Cancel** button, pressing ESC will have no
effect - unless an `MB_OK` button is present. If an `MB_OK` button is
displayed and the user presses ESC, the return value will be `IDOK`.

If the function fails, the return value is zero. To get extended error
information, call [GetLastError](https://learn.microsoft.com/en-us/windows/desktop/api/errhandlingapi/nf-errhandlingapi-getlasterror).

If the function succeeds, the return value is one of the following menu-item
values.

| Return Code   | Description                            |
| ------------- | -------------------------------------- |
| `IDABORT`     | The **Abort** button was selected.     |
| `IDCANCEL`    | The **Cancel** button was selected.    |
| `IDCONTINUE`  | The **Continue** button was selected.  |
| `IDIGNORE`    | The **Ignore** button was selected.    |
| `IDNO`        | The **No** button was selected.        |
| `IDOK`        | The **OK** button was selected.        |
| `IDRETRY`     | The **Retry** button was selected.     |
| `IDTRYAGAIN`  | The **Try Again** button was selected. |
| `IDYES`       | The **Yes** button was selected.       |

## Examples

In the following example, the application displays some information in a
message. The user must acknowledge the information by closing the message
box (by pressing the ESC key or clicking the **OK** button) before
proceeding. While the default option (`MB_APPLMODAL`) would accomplish that
when the `hwnd` parameter points to the application window, in this case the
window handler is not available. Therefore, `hwnd` is left undefined
(defaulting to `None`) and the `MB_TASKMODAL` option is used which disables
any other windows that belong to the same thread. `MB_SETFOREGROUND` and
`MB_TOPMOST` are also specified to ensure behavior consistent with
`MB_APPLMODAL`.

``` python
from messagebox inport *

MessageBox(
    text = 'Your data was successfully exported!',
    caption = 'Success',
    flags = MB_ICONINFORMATION | MB_OK | MB_TASKMODAL | MB_SETFOREGROUND | MB_TOPMOST
)
```

In the following example, the application displays a message box that prompts
the user for an action after an error condition has occurred. The message box
displays the message that describes the error condition and how to resolve
it. The `MB_YESNO` style directs `MessageBox` to provide two buttons with which
the user can choose how to proceed.

``` python
result = MessageBox(
    text = "temp.txt already exists.\nDo you want to replace it?",
    caption = "Confirm Save As",
    flags = MB_ICONEXCLAMATION | MB_YESNO
)

if result == IDYES:
    # TODO: add code
```

In the following example, the application displays a message box that prompts
the user for an action after an error condition has occurred. The message box
displays the message that describes the error condition and how to resolve
it. The `MB_CANCELTRYCONTINUE` style directs `MessageBox` to provide three
buttons with which the user can choose how to proceed. The `MB_DEFBUTTON2`
style sets the default focus on the second button of the message box, in this
case, the **Try Again** button.

``` python
result = MessageBox(
    text = "Resource not available\nDo you want to try again?",
    caption = "Account Details",
    flags = MB_ICONWARNING | MB_CANCELTRYCONTINUE | MB_DEFBUTTON2
)

match result:
    case IDCANCEL:
        # TODO: add code
    case IDTRYAGAIN:
        # TODO: add code
    case IDCONTINUE:
        # TODO: add code
```
