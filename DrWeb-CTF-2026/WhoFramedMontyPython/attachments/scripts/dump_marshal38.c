/*
 * Optional helper: inspect the raw Python 3.8 marshal code object.
 * Build against the libpython3.8.so.1.0 shipped in PyInstaller's CArchive.
 *
 * Usage (from the project root):
 *   gcc scripts/dump_marshal38.c -Lartifacts/pyinstaller_extracted \
 *     -Wl,-rpath,'$ORIGIN/../artifacts/pyinstaller_extracted' \
 *     -l:libpython3.8.so.1.0 -o scripts/dump_marshal38
 *   LD_LIBRARY_PATH=artifacts/pyinstaller_extracted \
 *     scripts/dump_marshal38 artifacts/pyinstaller_extracted
 */
#include <stdio.h>
#include <stdlib.h>
#include <wchar.h>

extern int Py_NoSiteFlag;
extern void Py_SetPath(const wchar_t *);
extern void Py_Initialize(void);
extern int PyRun_SimpleString(const char *);
extern int Py_FinalizeEx(void);

int main(int argc, char **argv) {
    const char *root = (argc > 1) ? argv[1] : "artifacts/pyinstaller_extracted";
    char path[8192];
    char source[8192];
    wchar_t wpath[8192];

    snprintf(path, sizeof(path), "%s/base_library.zip:%s", root, root);
    mbstowcs(wpath, path, sizeof(wpath) / sizeof(wpath[0]));

    Py_NoSiteFlag = 1;
    Py_SetPath(wpath);
    Py_Initialize();

    snprintf(source, sizeof(source),
        "import marshal, types\n"
        "p = r'%s/monty'\n"
        "co = marshal.loads(open(p, 'rb').read())\n"
        "def walk(c, depth=0):\n"
        " print('  '*depth, 'name=', c.co_name, 'line=', c.co_firstlineno)\n"
        " print('  '*depth, 'names=', c.co_names)\n"
        " print('  '*depth, 'vars=', c.co_varnames)\n"
        " print('  '*depth, 'consts=', repr(c.co_consts))\n"
        " print('  '*depth, 'bytecode=', c.co_code.hex())\n"
        " for x in c.co_consts:\n"
        "  if isinstance(x, types.CodeType): walk(x, depth+1)\n"
        "walk(co)\n", root);

    int rc = PyRun_SimpleString(source);
    Py_FinalizeEx();
    return rc;
}
