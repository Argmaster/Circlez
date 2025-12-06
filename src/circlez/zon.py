from __future__ import annotations

from typing import TypeAlias

import pyparsing as pp

comma = pp.Literal(",").suppress()
quote = pp.Literal('"').suppress()
open_bracket = pp.Literal(".{").set_name(".{").suppress()
close_bracket = pp.Literal("}").set_name("}").suppress()

key = (
    pp.Regex(r"\.[a-zA-Z_][a-zA-Z0-9_]+")
    .set_parse_action(lambda t: t[0][1:])
    .set_name("simple identifier")
) | (
    pp.Regex(r"@\"[^\"@]*\"")
    .set_parse_action(lambda t: t[0][2:-1])
    .set_name("arbitrary identifier")
)

boolean = (
    (pp.Literal("true") | pp.Literal("false"))
    .set_parse_action(lambda t: t[0] == "true")
    .set_name("boolean literal")
)


null = (
    pp.Literal("null")
    .set_parse_action(
        lambda _: pp.ParseResults([None])
    )  # None would be discarded if returned directly.
    .set_name("null literal")
)

string = (quote + pp.Regex(r'[^"]*') + quote).set_name("string literal")

number = (
    (
        pp.Regex(r"-?[0-9]+")
        .set_parse_action(lambda t: int(str(t[0])))
        .set_name("integer literal")
    )
    | (
        #               x.            .x      x.y
        pp.Regex(r"-?(([0-9]+\.)|(\.[0-9]+)|([0-9]+\.[0-9]+))(?:[eE][+-]?[1-9]+)?")
        .set_parse_action(lambda t: float(str(t[0])))
        .set_name("float literal")
    )
    | (
        pp.Regex(r"0x[a-fA-F0-9]+").set_parse_action(lambda t: int(str(t[0]), 16))
    ).set_name("hexadecimal integer literal")
)

array = pp.Forward()
struct = pp.Forward()

value = null | boolean | key | string | number | struct | array

array <<= (
    pp.Group(
        open_bracket
        + pp.ZeroOrMore(value + comma.suppress())
        + pp.Opt(value + pp.Opt(comma))
        + close_bracket
    )
    .set_parse_action(pp.ParseResults.as_list)
    .set_name("array")
)

key_value_pair = pp.Group(
    key.set_results_name("key", list_all_matches=True)
    + pp.Literal("=").suppress()
    + value.set_results_name("value", list_all_matches=True)
)

struct <<= (
    (
        open_bracket
        + pp.ZeroOrMore(key_value_pair + pp.Literal(",").suppress())
        + pp.Opt(key_value_pair + pp.Opt(pp.Literal(",")).suppress())
        + close_bracket
    )
    .set_parse_action(lambda t: dict(t.as_list()))
    .set_name("struct")
)

Zon: TypeAlias = "int | str | float | dict[str, Zon] | list[Zon]"


def loads(source: str) -> Zon:
    return value.parse_string(source)[0]  # type: ignore[pylance]


def dumps(zon: Zon) -> str:
    pass
