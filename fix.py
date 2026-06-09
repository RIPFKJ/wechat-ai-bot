content = open('D:/akasha/uia_sender.py', 'r', encoding='utf-8').read()
old = '                    self._window = w\n                    if cls != "WeChatMainWndForPC":\n                        self._is_electron = True\n                    return'
new = '                    self._window = w\n                    if cls != "WeChatMainWndForPC":\n                        self._is_electron = True\n                    try:\n                        import win32gui, win32con\n                        hwnd = w.NativeWindowHandle\n                        win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)\n                    except Exception:\n                        pass\n                    return'
result = content.replace(old, new)
if result == content:
    print('未找到目标代码，替换失败')
else:
    open('D:/akasha/uia_sender.py', 'w', encoding='utf-8').write(result)
    print('done')
