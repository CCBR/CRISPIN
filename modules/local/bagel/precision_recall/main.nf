

process BAGEL_PRECISION_RECALL {
    tag { meta.control }
    container "${params.container_bagel}"
    label 'process_single'

    input:
        tuple val(meta), path(bayes_factor)
        path mouse_refs
        val core_genes
        val non_essential_genes

    output:
        tuple val(meta), path("*.pr"), emit: pr

    script:
    """
    BAGEL.py pr \\
      -i ${bayes_factor} \\
      -o ${bayes_factor.getBaseName(2)}.pr \\
      -e "${core_genes}" \\
      -n "${non_essential_genes}"
    """

    stub:
    """
    touch ${bayes_factor.getBaseName(2)}.pr
    """
}
