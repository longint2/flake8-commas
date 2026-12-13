def foo(
    x=2 * 3
):
    pass

foo(
    2 * 1
)
foo(
    2
    * 3
)
foo(
    2
    *
    3
)
foo(
    2 *
    3
)
foo(
    2
    ** 3
)
foo(
    2
    **
    3
)
foo(
    2 **
    3
)

foo(
    2 * 1 + 3
)
foo(
    2 * (1 + 3)
)
foo(
    2
    * (1 + 3)
)
foo(
    2
    * (1 + 3,)
)
foo(
    3 + 2 * 1
)
foo(
    (3 + 2) * 1
)

foo(
    (
        2
        ** 3
    )
)

foo(
    *(
        2
        ** 3
    )
)

foo(
    2 * 3,  # unpacking after arithmetic
    *args
)
