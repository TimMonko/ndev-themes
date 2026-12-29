from npe2 import PluginManager


def test_theme_is_available_in_napari():
    from napari.utils.theme import available_themes, get_theme

    pm = PluginManager.instance()
    pm.discover()
    contributed = {
        theme.id: theme
        for theme in pm.get_manifest('ndev-themes').contributions.themes
    }
    assert set(contributed) == {'ndev-cozy'}

    from napari.plugins import _initialize_plugins

    _initialize_plugins()
    assert 'ndev-cozy' in available_themes()

    canvas = contributed['ndev-cozy'].colors.canvas
    assert get_theme('ndev-cozy').canvas.as_rgb_tuple() == (
        canvas.as_rgb_tuple()
    )
