obj-m += load_the_module.o
load_the_module-y := module_main.o

KERNEL_BUILD_DIR ?= /usr/src/linux-headers-6.1.0-50-amd64
SIGN_FILE ?= $(KERNEL_BUILD_DIR)/scripts/sign-file
PRIV_KEY ?= $(CURDIR)/keys/signing_key.priv
PUB_CERT ?= $(CURDIR)/keys/signing_key.x509
MODULE_KO ?= $(CURDIR)/load_the_module.ko

.PHONY: all sign clean
all:
	$(MAKE) -C "$(KERNEL_BUILD_DIR)" M="$(CURDIR)" modules

sign: all
	$(SIGN_FILE) sha256 "$(PRIV_KEY)" "$(PUB_CERT)" "$(MODULE_KO)"

clean:
	$(MAKE) -C "$(KERNEL_BUILD_DIR)" M="$(CURDIR)" clean
