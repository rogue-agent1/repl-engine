#!/usr/bin/env python3
"""REPL — interactive calculator with history and variables."""
import sys, math
def repl():
    env={"pi":math.pi,"e":math.e,"tau":math.tau}
    history=[]; funcs={"sin":math.sin,"cos":math.cos,"tan":math.tan,"sqrt":math.sqrt,"log":math.log,"abs":abs,"round":round,"min":min,"max":max}
    print("  REPL Calculator (type 'quit' to exit)")
    while True:
        try: line=input("  >>> ").strip()
        except (EOFError,KeyboardInterrupt): print(); break
        if not line: continue
        if line in("quit","exit"): break
        if line=="history": [print(f"  [{i}] {h}") for i,h in enumerate(history)]; continue
        if line=="vars": [print(f"  {k} = {v}") for k,v in env.items() if k not in("pi","e","tau")]; continue
        history.append(line)
        if "=" in line and not any(line.startswith(f"{op}=") for op in "!<>"):
            var,expr=line.split("=",1)
            try: env[var.strip()]=eval(expr.strip(),{"__builtins__":{}},dict(**env,**funcs)); print(f"  {var.strip()} = {env[var.strip()]}")
            except Exception as e: print(f"  Error: {e}")
        else:
            try: result=eval(line,{"__builtins__":{}},dict(**env,**funcs)); env["_"]=result; print(f"  {result}")
            except Exception as e: print(f"  Error: {e}")
def cli():
    if sys.argv[1:]:
        env={"pi":math.pi,"e":math.e}; funcs={"sin":math.sin,"cos":math.cos,"sqrt":math.sqrt,"abs":abs}
        expr=" ".join(sys.argv[1:])
        print(f"  {expr} = {eval(expr,{'__builtins__':{}},dict(**env,**funcs))}")
    else: repl()
if __name__=="__main__": cli()
