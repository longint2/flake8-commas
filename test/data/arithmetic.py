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

# Other bracket contexts
[
    2 * 3
]
[
    2 * 3,
    *items
]
{
    2 * 3
}
{
    2 * 3,
    *items
}
{
    'a': 2 ** 3
}
{
    'a': 2 * 3,
    **other
}
(
    2 * 3,
    4 ** 5
)
(
    2 * 3,
    *items
)
a[
    1,
    2 * 3
]

# Nested bracket interactions
foo(
    **{
        'a': 2 * 3
    }
)
foo(
    [
        *items
    ] * 2
)
foo(
    bar(
        *items
    ) * 2
)
foo(
    a[0] * 2
)
foo(
    lambda *args: args
)

# Function definitions with arithmetic and unpacking
def bar(
    a=2 * 3,
    *args
):
    pass

def baz(
    a=2 * 3,
    **kwargs
):
    pass

def qux(
    *,
    a=2 * 3
):
    pass

# Comments around * and **
foo(
    # comment before unpack
    *args
)
foo(
    2
    # comment before arithmetic
    * 3
)

# Negative cases
foo(
    2 * 3,
)
[
    2 * 3,
]
{
    'a': 2 ** 3,
}
def good(
    x=2 * 3,
):
    pass
foo(2 * 3)
(
    2 * 3
)
(
    2
    * 3
)
(
    2
    ** 3
)
a[
    2 * 3
]
[
    x * 2
    for x in items
]
{
    k: v ** 2
    for k, v in items
}
foo(
    x * 2
    for x in items
)
foo(2 * 3,)

