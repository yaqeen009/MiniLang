; ModuleID = "mini_module"
target triple = "unknown-unknown-unknown"
target datalayout = ""

declare i32 @"printf"(i8* %".1", ...)

define void @"main"()
{
entry:
  %"i" = alloca i32
  store i32 0, i32* %"i"
  br label %"whilecond"
whilecond:
  %"i.1" = load i32, i32* %"i"
  %"gttmp" = icmp sgt i32 %"i.1", 3
  br i1 %"gttmp", label %"whilebody", label %"whilecont"
whilebody:
  %"i.2" = load i32, i32* %"i"
  %".5" = bitcast [4 x i8]* @"fmt" to i8*
  %".6" = call i32 (i8*, ...) @"printf"(i8* %".5", i32 %"i.2")
  %"i.3" = load i32, i32* %"i"
  %"addtmp" = add i32 %"i.3", 1
  %"i.4" = alloca i32
  store i32 %"addtmp", i32* %"i.4"
  br label %"whilecond"
whilecont:
  ret void
}

@"fmt" = constant [4 x i8] c"%d\0a\00"