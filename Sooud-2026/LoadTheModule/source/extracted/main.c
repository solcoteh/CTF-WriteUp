#include <linux/init.h>
#include <linux/kernel.h>
#include <linux/module.h>

MODULE_LICENSE("GPL");
MODULE_AUTHOR("Sooud Challenge Team");
MODULE_DESCRIPTION("Signed kernel module build pipeline challenge");
MODULE_VERSION("1.0.0");

static int __init load_the_module_init(void)
{
	pr_info("load_the_module: module initialized (sooud-devsecops-ok)\n");
	return 0;
}

static void __exit load_the_module_exit(void)
{
	pr_info("load_the_module: module unloaded\n");
}

module_init(load_the_module_init);
module_exit(load_the_module_exit);
