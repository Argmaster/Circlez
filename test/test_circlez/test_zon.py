from __future__ import annotations

from circlez import zon


def test_null() -> None:
    assert zon.loads("null") is None


def test_bool() -> None:
    assert zon.loads("true") is True
    assert zon.loads("false") is False


def test_int() -> None:
    assert zon.loads("1") == 1
    assert zon.loads("\n1\n") == 1
    assert zon.loads("\t1\n") == 1
    assert zon.loads("\t1") == 1
    assert zon.loads("1\n") == 1
    assert zon.loads(" 001\n") == 1


def test_float() -> None:
    assert zon.loads("1.") == 1.0
    assert zon.loads("\n.1\n") == 0.1  # noqa: PLR2004
    assert zon.loads("\t1.0\n") == 1.0
    assert zon.loads("\t1e0") == 1.0
    assert zon.loads("\n1.000") == 1.0
    assert zon.loads(" 0001.00\n") == 1.0


def test_negative_int() -> None:
    assert zon.loads("-1") == -1
    assert zon.loads("\n-1\n") == -1
    assert zon.loads("\t-1\n") == -1
    assert zon.loads("\t-1") == -1
    assert zon.loads("-1\n") == -1
    assert zon.loads(" -001\n") == -1


def test_negative_float() -> None:
    assert zon.loads("-1.") == -1.0
    assert zon.loads("\n-.1\n") == -0.1  # noqa: PLR2004
    assert zon.loads("\t-1.0\n") == -1.0
    assert zon.loads("\t-1e0") == -1.0
    assert zon.loads("\n-1.000") == -1.0
    assert zon.loads(" -0001.00\n") == -1.0


def test_simple_identifier() -> None:
    assert zon.loads("\n.foo") == "foo"
    assert zon.loads(".foo\n") == "foo"
    assert zon.loads(" .foo\t") == "foo"


def test_arbitrary_identifier() -> None:
    assert zon.loads('\n@"foo and bar"') == "foo and bar"
    assert zon.loads('@"foo and bar"\n') == "foo and bar"
    assert zon.loads(' @"foo and bar"\t') == "foo and bar"
    assert zon.loads('@"foo & bar"') == "foo & bar"
    assert zon.loads('@".!foo & bar"') == ".!foo & bar"


def test_list_1_element_str() -> None:
    assert zon.loads(r""".{"Example Zon"}""") == ["Example Zon"]


def test_list_1_element_int() -> None:
    assert zon.loads(r""".{123}""") == [123]


def test_list_1_element_float() -> None:
    assert zon.loads(r""".{.01}""") == [0.01]


def test_list_1_element_bool() -> None:
    assert zon.loads(r""".{true}""") == [True]


def test_list_3_element() -> None:
    assert zon.loads(r""".{"Example Zon", 123, true}""") == ["Example Zon", 123, True]


def test_empty_dict() -> None:
    assert isinstance(obj := zon.loads(".{}"), dict)
    assert len(obj) == 0


def test_dict() -> None:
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


def test_nested_list() -> None:
    assert zon.loads(r"""
.{
    .items = .{ 1, 2, 3 },
}
""") == {"items": [1.0, 2.0, 3.0]}


def test_nested_dict() -> None:
    assert zon.loads(r"""
.{
    .{ .foo = "bar", .baz = 42 },
    .{ .qux = true, .quux = "hello" },
}
""") == [{"foo": "bar", "baz": 42.0}, {"qux": True, "quux": "hello"}]
