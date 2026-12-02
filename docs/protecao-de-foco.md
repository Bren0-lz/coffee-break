# Proteção de foco no Coffee Break

## Comportamento

- A proteção vale para sessões de foco de 15 a 120 minutos. Antes de começar, o jogador escolhe se quer silenciar interrupções, fixar a cafeteria ou combinar as duas opções. As escolhas começam desligadas. A pausa de cinco minutos roda sem proteções.
- O silêncio requer acesso ao Não Perturbe nas configurações do Android. Se a pessoa negar ou revogar o acesso, a sessão pode continuar e a interface informa que o silêncio está indisponível. Depois de conceder a autorização, a pessoa volta à cafeteria e inicia a sessão.
- A regra própria do Coffee Break suprime sons, vibrações e avisos visuais de notificações de acordo com o Android. Ela permite alarmes, ligações de contatos favoritos e chamadas repetidas, sujeitas às demais regras ativas no aparelho. Os aplicativos continuam recebendo mensagens. A configuração vale no Android 10 ou posterior.
- Em celular pessoal, o Android pede confirmação para fixar a tela. Início e Recentes deixam de alternar aplicativos enquanto a fixação está ativa, e o gesto de desafixar do sistema segue disponível. Se a fixação for recusada ou encerrada pelo sistema, o temporizador segue rodando. Em aparelho dedicado, um administrador pode autorizar o pacote `br.edu.iff.coffeebreak` para o modo quiosque (*lock task*). A opção mostra qual modo está disponível antes do início. As escolhas ficam disponíveis para a próxima sessão enquanto o jogo estiver aberto. Cabe ao administrador configurar recursos como barra de status e políticas de saída.
- Em uma sessão ativa, **Fechar cafeteria** abre uma confirmação com os minutos completos e a recompensa estimada. Ao confirmar, o jogo registra o encerramento e libera as proteções. Voltar mantém a cafeteria aberta enquanto a fixação ou o quiosque estão ativos. Ao vencer o prazo, o jogo libera as proteções e credita a recompensa total ao consolidar a sessão.
- Bloqueio seletivo de outros apps, exceções por aplicativo e tolerância de cinco segundos pertencem ao modo de foco que permite alternar entre apps. O modo de tela fixada cobre a permanência na cafeteria.

## Engenharia

- O JavaScript mantém o temporizador, a confirmação, a navegação e a recompensa. O SQLite é a fonte de verdade de cada sessão e registra o encerramento de forma idempotente. Só uma sessão pode estar aberta. Para vincular as chamadas nativas, inserir uma sessão retorna seu identificador e prazo. Instalações anteriores usam o mesmo esquema de banco.
- Uma extensão local Expo em Kotlin fica em `mobile/modules/focus-protection/`. O *prebuild* liga o módulo e incorpora o manifesto da biblioteca. A integração exige uma compilação nativa. Em clientes sem a extensão, a cafeteria continua disponível com o temporizador.
- O código nativo grava o ID, o prazo e as proteções que pertencem à sessão antes de acionar o Android. A regra de silêncio usa um URI próprio e uma atividade de configuração do app. O encerramento desativa e remove apenas a regra da cafeteria. A fixação registra se a tarefa foi iniciada pela cafeteria, para deixar outros bloqueios a cargo de quem os ativou.
- A limpeza usa um temporizador nativo no processo e um alarme persistente do Android. Quando o Android permite alarmes exatos, o app agenda a liberação no prazo mesmo em repouso. No Android 12 ou posterior, a pessoa pode conceder esse acesso separadamente. O alarme de reserva continua disponível quando o acesso é negado ou revogado, com possível atraso devido ao agrupamento do sistema. A reconciliação ao voltar ao app é imediata e usa o prazo persistido. Ao reiniciar o aparelho, o receptor libera as proteções anteriores assim que o Android envia o evento de inicialização. Se o usuário forçar a parada ou o sistema impedir a limpeza em segundo plano, ela é refeita na próxima abertura. Se a permissão do Não Perturbe for revogada com a regra ativa, o Android controla a regra até que o acesso seja restaurado ou o usuário a remova nas configurações.
- O fechamento usa o ID da sessão. O alarme consulta o ID e o prazo persistidos antes de liberar as proteções. Confirmações atrasadas e alarmes repetidos preservam uma sessão mais recente. Falhas parciais mantêm o estado necessário para tentar a limpeza novamente. A interface consulta o estado do Android para refletir a confirmação ou saída da fixação e a disponibilidade do silêncio. O Android 10 a 14 permite conferir a existência e habilitação da regra, e o Android 15 em diante também expõe seu estado de ativação.

## Validação

| Cenário | Resultado esperado |
| --- | --- |
| Acesso ao Não Perturbe concedido, negado ou revogado | Estado correspondente na tela. A cafeteria inicia com as proteções disponíveis. |
| Mensagem comum, alarme e ligação de favorito | Mensagem sem interrupção conforme o modo ativo. Alarme e ligação passam conforme as exceções e as outras regras do aparelho. |
| Regra de Não Perturbe do usuário já ativa | Encerrar a sessão libera a regra da cafeteria e preserva as outras regras do sistema. |
| Fixação aceita, recusada ou desfeita pelo sistema | Estado real refletido na tela. O temporizador segue até o prazo ou o fechamento. |
| Início, Recentes, Voltar e gesto de desafixar | Com a tela fixada, Início e Recentes não alternam apps. O gesto do sistema libera a tela em celular pessoal. Testar navegação por gestos e por botões. |
| Fechamento antecipado com confirmação e alternativa de continuar | O cancelamento deixa o relógio ativo. A confirmação libera as proteções e credita uma única vez os minutos completos. |
| Prazo com tela bloqueada, processo encerrado pelo sistema ou reinício | Limpeza pelo agendamento nativo ou pela recuperação. O prazo original determina a recompensa e impede cobrança dupla. |
| Aparelho gerenciado com e sem pacote autorizado | Somente o pacote autorizado entra em quiosque. O botão de fechar e o prazo liberam a tarefa iniciada pela cafeteria. |
| Pausa, instalação atualizada e cliente sem extensão | Pausa sem proteções. Histórico e saldo preservados. Temporizador funcional sem o módulo. |

Testar em Android pessoal com Android 10 a 14 e Android 15 ou posterior. Para validar o quiosque, usar um aparelho dedicado já gerenciado e autorizado. [Não Perturbe](https://developer.android.com/reference/android/app/NotificationManager) · [Lock task](https://developer.android.com/work/dpc/dedicated-devices/lock-task-mode) · [Alarmes e repouso](https://developer.android.com/develop/background-work/services/alarms/schedule)
