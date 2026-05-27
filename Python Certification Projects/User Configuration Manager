def add_setting(settings, pair):
    if not isinstance(settings, dict) or not isinstance(pair, tuple):
        return "Please enter a valid dictionary of settings and key-value pair."
    key, value = pair
    key, value = key.lower(), value.lower()
    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, pair):
    if not isinstance(settings, dict) or not isinstance(pair, tuple):
        return "Please enter a valid dictionary of settings and key-value pair."
    key, value = pair
    key, value = key.lower(), value.lower()
    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, key):
    if not isinstance(settings, dict) or not isinstance(key, str):
        return "Please enter a valid dictionary of settings and key string."
    key = key.lower()
    if key in settings:
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!"

def view_settings(settings):
    if not isinstance(settings, dict):
        return "Please enter a valid dictionary of settings."
    if len(settings) == 0:
        return "No settings available."
    else:
        settinglist = "Current User Settings:\n"
        for key, value in settings.items():
            settinglist += key.capitalize() + ": " + value + "\n"
        return settinglist

def test():
    test_settings = {'color range': 'rgb', 'brightness': 'low', 'volume': 'medium'}
    print(view_settings(test_settings))
    print(add_setting(test_settings, ('Refresh Rate', '120 Hz')))
    print(update_setting(test_settings, ('Brightness', 'HIGH')))
    print(delete_setting(test_settings, 'color range'))
    print('\n' + view_settings(test_settings))

test()
