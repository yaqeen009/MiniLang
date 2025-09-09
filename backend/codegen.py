from llvmlite import ir
from frontend.astNodes import (
    Program, VarDecl, PrintStmt, BinaryOp, Number, Identifier,
    IfStmt, WhileStmt, BlockStmt
)

class CodeGenerator:
    def __init__(self):
        self.module = ir.Module(name="mini_module")
        self.builder = None
        self.func = None
        self.symbol_table = {}
        self.fmt_var = None  # reuse single global printf format

    def generate(self, node):
        self._declare_printf_function()
        self._create_main_function()
        self.codegen(node)
        self.builder.ret_void()
        return str(self.module)

    def _create_main_function(self):
        func_type = ir.FunctionType(ir.VoidType(), [])
        self.func = ir.Function(self.module, func_type, name="main")
        block = self.func.append_basic_block(name="entry")
        self.builder = ir.IRBuilder(block)

    def _declare_printf_function(self):
        voidptr_ty = ir.IntType(8).as_pointer()
        printf_ty = ir.FunctionType(ir.IntType(32), [voidptr_ty], var_arg=True)
        ir.Function(self.module, printf_ty, name="printf")

    def codegen(self, node):
        method_name = f"codegen_{type(node).__name__}"
        method = getattr(self, method_name, self.generic_codegen)
        return method(node)

    def generic_codegen(self, node):
        raise Exception(f"No codegen method for {type(node).__name__}")

    # ---- Program ----
    def codegen_Program(self, node: Program):
        for stmt in node.statements:
            self.codegen(stmt)

    # ---- Block ----
    def codegen_BlockStmt(self, node: BlockStmt):
        for stmt in node.statements:
            self.codegen(stmt)

    # ---- Variable Declaration ----
    def codegen_VarDecl(self, node: VarDecl):
        value = self.codegen(node.expr)
        var_addr = self.builder.alloca(ir.IntType(32), name=node.name)
        self.builder.store(value, var_addr)
        self.symbol_table[node.name] = var_addr

    # ---- Print ----
    def codegen_PrintStmt(self, node: PrintStmt):
        value = self.codegen(node.expr)

        if self.fmt_var is None:
            fmt_str = "%d\n\0"
            fmt_bytes = bytearray(fmt_str.encode("utf8"))
            self.fmt_var = ir.GlobalVariable(
                self.module,
                ir.ArrayType(ir.IntType(8), len(fmt_bytes)),
                name="fmt"
            )
            self.fmt_var.global_constant = True
            self.fmt_var.initializer = ir.Constant(
                ir.ArrayType(ir.IntType(8), len(fmt_bytes)),
                fmt_bytes
            )

        fmt_ptr = self.builder.bitcast(self.fmt_var, ir.IntType(8).as_pointer())
        printf = self.module.get_global("printf")
        self.builder.call(printf, [fmt_ptr, value])

    # ---- Expressions ----
    def codegen_Number(self, node: Number):
        return ir.Constant(ir.IntType(32), node.value)

    def codegen_Identifier(self, node: Identifier):
        var_addr = self.symbol_table.get(node.name)
        if var_addr is None:
            raise Exception(f"Undefined variable '{node.name}'")
        return self.builder.load(var_addr, name=node.name)

    def codegen_BinaryOp(self, node: BinaryOp):
        left = self.codegen(node.left)
        right = self.codegen(node.right)

        if node.op == '+':
            return self.builder.add(left, right, name="addtmp")
        elif node.op == '-':
            return self.builder.sub(left, right, name="subtmp")
        elif node.op == '*':
            return self.builder.mul(left, right, name="multmp")
        elif node.op == '/':
            return self.builder.sdiv(left, right, name="divtmp")
        elif node.op == '>':
            return self.builder.icmp_signed('>', left, right, name="gttmp")
        elif node.op == '<':
            return self.builder.icmp_signed('<', left, right, name="lttmp")
        elif node.op == '>=':
            return self.builder.icmp_signed('>=', left, right, name="gtetmp")
        elif node.op == '<=':
            return self.builder.icmp_signed('<=', left, right, name="ltetmp")
        elif node.op == '==':
            return self.builder.icmp_signed('==', left, right, name="eqtmp")
        elif node.op == '!=':
            return self.builder.icmp_signed('!=', left, right, name="neqtmp")
        else:
            raise Exception(f"Unknown binary operator {node.op}")

    # ---- If ----
    def codegen_IfStmt(self, node: IfStmt):
        cond_val = self.codegen(node.condition)

        then_bb = self.func.append_basic_block("then")
        else_bb = self.func.append_basic_block("else") if node.else_block else None
        merge_bb = self.func.append_basic_block("ifcont")

        if else_bb:
            self.builder.cbranch(cond_val, then_bb, else_bb)
        else:
            self.builder.cbranch(cond_val, then_bb, merge_bb)

        # Then block
        self.builder.position_at_start(then_bb)
        self.codegen(node.then_block)
        self.builder.branch(merge_bb)

        # Else block
        if node.else_block:
            self.builder.position_at_start(else_bb)
            self.codegen(node.else_block)
            self.builder.branch(merge_bb)

        self.builder.position_at_start(merge_bb)

    # ---- While ----
    def codegen_WhileStmt(self, node: WhileStmt):
        cond_bb = self.func.append_basic_block("whilecond")
        body_bb = self.func.append_basic_block("whilebody")
        merge_bb = self.func.append_basic_block("whilecont")

        self.builder.branch(cond_bb)

        # Condition
        self.builder.position_at_start(cond_bb)
        cond_val = self.codegen(node.condition)
        self.builder.cbranch(cond_val, body_bb, merge_bb)

        # Body
        self.builder.position_at_start(body_bb)
        self.codegen(node.body)
        self.builder.branch(cond_bb)

        # Continue after while
        self.builder.position_at_start(merge_bb)
