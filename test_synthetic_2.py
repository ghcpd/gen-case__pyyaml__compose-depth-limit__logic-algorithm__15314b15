import yaml


def test_recursive_mapping_with_self_reference():
    """Test that a mapping containing a self-referencing alias loads correctly.

    YAML anchors on collection nodes must be registered before their children
    are composed so that aliases within the collection can reference the
    collection itself.
    """
    yaml_input = "&id001\na: *id001\nb: 1\n"
    data = yaml.load(yaml_input, Loader=yaml.FullLoader)
    assert isinstance(data, dict)
    assert data['a'] is data
    assert data['b'] == 1
