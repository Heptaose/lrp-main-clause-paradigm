from inspect import signature  # py内置模块方法,用于获取函数的参数信息


@dataclass
class B:

    func: callable

    def __sub__(self, other: list | tuple):

        
        return self.val - other

    def __rsub__(self, other):
        # other - b
        print(f"b({self.val}) 作为被减数（右边）")
        return other - self.val

def lrp_converter(lrp_prefix: str = "$") -> callable:

    def decorator(func: callable) -> callable:
        def wrapper(*args, **kwargs):

            rp_list = signature(func)

            for name in rp_list:


            return func(**lrp_args)
        return wrapper
    return decorator


# Python does not allow `$` in identifiers, so we use `lrp_` prefix instead
@lrp_converter("lrp_")
def between(lrp_lower: int | float,
            lrp_upper: int | float,
            lower: int | float = 0,
            upper: int | float = 100) -> bool:
    return lower <= lrp_lower <= lrp_upper and lrp_lower <= lrp_upper <= upper

# Native-like simulation using Python syntax (non-pure LRP):
[30, 70] - between                 # True (using default 0, 100)
[30, 70] - between - [10, 80]      # False

# Pure LRP (using the lrp_evalier preprocessor on strings)
lrp_evalier("30 70 between")            # True (using default 0, 100)
lrp_evalier("30 70 between 10 80")      # False