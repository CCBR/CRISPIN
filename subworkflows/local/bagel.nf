include { BAGEL_FOLD_CHANGE      } from '../../modules/local/bagel/fold_change'
include { BAGEL_BAYES_FACTOR     } from '../../modules/local/bagel/bayes_factor'
include { BAGEL_PRECISION_RECALL } from '../../modules/local/bagel/precision_recall'

workflow BAGEL {
    take:
        ch_count

    main:
        is_mouse = params.bagel_species == 'mouse'
        mouse_refs = is_mouse ? file("${projectDir}/assets/bagel", checkIfExists: true) : []
        core_genes = params.bagel_core_essential_genes ?: (is_mouse ? 'bagel/CEG_mouse.txt' : '/opt2/bagel-2.0-115/CEGv2.txt')
        non_essential_genes = params.bagel_non_essential_genes ?: (is_mouse ? 'bagel/NEG_mouse.txt' : '/opt2/bagel-2.0-115/NEGv1.txt')
        BAGEL_FOLD_CHANGE(ch_count)
        BAGEL_BAYES_FACTOR(BAGEL_FOLD_CHANGE.out.fc, mouse_refs, core_genes, non_essential_genes)
        BAGEL_PRECISION_RECALL(BAGEL_BAYES_FACTOR.out.bf, mouse_refs, core_genes, non_essential_genes)

    emit:
        fold_change = BAGEL_FOLD_CHANGE.out.fc
        count_norm = BAGEL_FOLD_CHANGE.out.count_norm
        bayes_factor = BAGEL_BAYES_FACTOR.out.bf
        prec_rec = BAGEL_PRECISION_RECALL.out.pr
}
