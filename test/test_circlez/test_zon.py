from __future__ import annotations

from circlez import zon

SAMPLE_LIST_STR = """.{
    .{
        .foo = .{
            "spam:{ram}",
        },
        .bar = "spam:{ram}_dog",
    },
    .{
        .foo = .{
            "spam:{ram}",
        },
        .bar = "spam:{ram}_sticks",
    },
    .{
        .foo = .{
            "spam:{ram}",
        },
        .bar = "2 spam:{ram}_bricks",
    },
    .{
        .foo = .{
            "spam:slate",
        },
        .bar = "spam:foo_stone",
    },
}"""
SAMPLE_LIST_STR_FLAT = """.{.{.foo = .{"spam:{ram}"},.bar = "spam:{ram}_dog"},.{.foo = .{"spam:{ram}"},.bar = "spam:{ram}_sticks"},.{.foo = .{"spam:{ram}"},.bar = "2 spam:{ram}_bricks"},.{.foo = .{"spam:slate"},.bar = "spam:foo_stone"}}"""  # noqa: E501
SAMPLE_LIST_OBJ = [
    {
        "foo": ["spam:{ram}"],
        "bar": "spam:{ram}_dog",
    },
    {
        "foo": ["spam:{ram}"],
        "bar": "spam:{ram}_sticks",
    },
    {
        "foo": ["spam:{ram}"],
        "bar": "2 spam:{ram}_bricks",
    },
    {
        "foo": ["spam:slate"],
        "bar": "spam:foo_stone",
    },
]


class TestLoad:
    def test_null(self) -> None:
        assert zon.loads("null") is None

    def test_bool(self) -> None:
        assert zon.loads("true") is True
        assert zon.loads("false") is False

    def test_int(self) -> None:
        assert zon.loads("1") == 1
        assert zon.loads("\n1\n") == 1
        assert zon.loads("\t1\n") == 1
        assert zon.loads("\t1") == 1
        assert zon.loads("1\n") == 1
        assert zon.loads(" 001\n") == 1

    def test_float(self) -> None:
        assert zon.loads("1.") == 1.0
        assert zon.loads("\n.1\n") == 0.1  # noqa: PLR2004
        assert zon.loads("\t1.0\n") == 1.0
        assert zon.loads("\t1e0") == 1.0
        assert zon.loads("\n1.000") == 1.0
        assert zon.loads(" 0001.00\n") == 1.0

    def test_negative_int(self) -> None:
        assert zon.loads("-1") == -1
        assert zon.loads("\n-1\n") == -1
        assert zon.loads("\t-1\n") == -1
        assert zon.loads("\t-1") == -1
        assert zon.loads("-1\n") == -1
        assert zon.loads(" -001\n") == -1

    def test_negative_float(self) -> None:
        assert zon.loads("-1.") == -1.0
        assert zon.loads("\n-.1\n") == -0.1  # noqa: PLR2004
        assert zon.loads("\t-1.0\n") == -1.0
        assert zon.loads("\t-1e0") == -1.0
        assert zon.loads("\n-1.000") == -1.0
        assert zon.loads(" -0001.00\n") == -1.0

    def test_simple_identifier(self) -> None:
        assert zon.loads("\n.foo") == "foo"
        assert zon.loads(".foo\n") == "foo"
        assert zon.loads(" .foo\t") == "foo"

    def test_arbitrary_identifier(self) -> None:
        assert zon.loads('\n@"foo and bar"') == "foo and bar"
        assert zon.loads('@"foo and bar"\n') == "foo and bar"
        assert zon.loads(' @"foo and bar"\t') == "foo and bar"
        assert zon.loads('@"foo & bar"') == "foo & bar"
        assert zon.loads('@".!foo & bar"') == ".!foo & bar"

    def test_list_1_element_str(self) -> None:
        assert zon.loads(r""".{"Example Zon"}""") == ["Example Zon"]

    def test_list_1_element_int(self) -> None:
        assert zon.loads(r""".{123}""") == [123]

    def test_list_1_element_float(self) -> None:
        assert zon.loads(r""".{.01}""") == [0.01]

    def test_list_1_element_bool(self) -> None:
        assert zon.loads(r""".{true}""") == [True]

    def test_list_3_element(self) -> None:
        assert zon.loads(r""".{"Example Zon", 123, true}""") == [
            "Example Zon",
            123,
            True,
        ]

    def test_empty_dict(self) -> None:
        assert isinstance(obj := zon.loads(".{}"), dict)
        assert len(obj) == 0

    def test_dict(self) -> None:
        assert zon.loads(r"""
    .{
        .name = "Example Zon",
        .id = 123,
        .active = true,
    }
    """) == {
            "name": "Example Zon",
            "id": 123,
            "active": True,
        }

    def test_nested_list(self) -> None:
        assert zon.loads(r"""
    .{
        .items = .{ 1, 2, 3 },
    }
    """) == {"items": [1.0, 2.0, 3.0]}

    def test_nested_dict(self) -> None:
        assert zon.loads(r"""
    .{
        .{ .foo = "bar", .baz = 42 },
        .{ .qux = true, .quux = "hello" },
    }
    """) == [{"foo": "bar", "baz": 42.0}, {"qux": True, "quux": "hello"}]


class TestDump:
    def test_int(self) -> None:
        assert zon.dumps(1) == "1"

    def test_float(self) -> None:
        assert zon.dumps(1.0) == "1.0"

    def test_str(self) -> None:
        assert zon.dumps("foo") == '"foo"'

    def test_sample_flat(self) -> None:
        assert zon.dumps(SAMPLE_LIST_OBJ) == SAMPLE_LIST_STR_FLAT

    def test_sample_indented(self) -> None:
        assert zon.dumps(SAMPLE_LIST_OBJ, indent="    ") == SAMPLE_LIST_STR
