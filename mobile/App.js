import React, { useCallback, useEffect, useState } from 'react';
import { Alert, AppState, BackHandler, Image, Pressable, ScrollView, StatusBar, StyleSheet, Switch, Text, View } from 'react-native';
import { requireOptionalNativeModule } from 'expo';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { openDatabaseSync } from 'expo-sqlite';
import { CAFES, focusedMinutes, openGame, PRESETS } from './src/game';

const protection = requireOptionalNativeModule('CoffeeBreakFocusProtection');
const scenes = [require('./assets/cafe-1.png'), require('./assets/cafe-2.png'), require('./assets/cafe-3.png')];
const tabs = ['Cafeteria', 'Loja', 'Histórico'];
const colors = { paper: '#FAF6EB', green: '#263E33', rust: '#954723', muted: '#565D50', line: '#D7D1BE' };

function clock(milliseconds) {
  const seconds = Math.max(0, Math.ceil(milliseconds / 1000));
  return [Math.floor(seconds / 60), seconds % 60].map(v => String(v).padStart(2, '0')).join(':');
}

function Action({ children, onPress, secondary, disabled }) {
  return <Pressable accessibilityRole="button" disabled={disabled} accessibilityState={{ disabled: !!disabled }}
    onPress={onPress} style={({ pressed }) => [s.action, secondary && s.secondary, { opacity: disabled ? 0.5 : pressed ? 0.8 : 1 }]}>
    <Text style={[s.actionText, secondary && s.secondaryText]}>{children}</Text>
  </Pressable>;
}

function CafeCard({ stage }) {
  return <View style={s.card}>
    <Image source={scenes[stage]} style={s.scene} resizeMode="stretch" accessible={false} />
    <View style={s.caption}>
      <Text style={s.cafeName}>{CAFES[stage].name}</Text>
      <Text style={s.level}>NÍVEL {stage + 1}/3</Text>
    </View>
  </View>;
}

function ProtectionOptions({ status, choices, setChoices }) {
  if (!protection) return null;
  return <View style={s.options}>
    {status.silenceSupported && <>
      <View style={s.option}>
        <Text style={s.optionLabel}>Silenciar interrupções</Text>
        <Switch accessibilityLabel="Silenciar interrupções" value={choices.silence}
          onValueChange={silence => setChoices({ ...choices, silence })} />
      </View>
      {choices.silence && !status.silenceAllowed &&
        <Action secondary onPress={() => protection.openSilenceSettings().catch(() =>
          Alert.alert('Acesso ao Não Perturbe', 'Abra as configurações do Android e autorize o Coffee Break.'))}>
          Autorizar Não Perturbe
        </Action>}
      {choices.silence && status.silenceAllowed &&
        <Text style={s.copy}>A regra permite alarmes, chamadas de favoritos e chamadas repetidas.</Text>}
    </>}
    <View style={s.option}>
      <Text style={s.optionLabel}>{status.canKiosk ? 'Usar modo quiosque' : 'Fixar cafeteria na tela'}</Text>
      <Switch accessibilityLabel={status.canKiosk ? 'Usar modo quiosque' : 'Fixar cafeteria na tela'}
        value={choices.pin} onValueChange={pin => setChoices({ ...choices, pin })} />
    </View>
    {choices.pin && <Text style={s.copy}>{status.canKiosk
      ? 'Use Fechar cafeteria para sair antes do prazo.'
      : 'Confirme a fixação no Android. O gesto de desafixar do aparelho continua disponível.'}</Text>}
    {(choices.silence || choices.pin) && status.canScheduleExact === false && <>
      <Text style={s.copy}>Com a tela apagada, o Android pode atrasar a liberação das proteções.</Text>
      <Action secondary onPress={() => protection.openAlarmSettings().catch(() =>
        Alert.alert('Acesso a alarmes exatos', 'Confira o acesso a alarmes e lembretes nas configurações do Android.'))}>
        Permitir liberação no horário
      </Action>
    </>}
  </View>;
}

function Focus({ state, now, apply, game, startFocus, status, choices, setChoices }) {
  const [minutes, setMinutes] = useState(25);
  const last = state.last;
  const active = last && last.ended === null;
  function stop() {
    const id = last.id;
    const finish = () => apply(() => game.close(id, Date.now()));
    if (last.kind === 'break') return finish();
    const earned = focusedMinutes(last, Date.now());
    Alert.alert('Fechar cafeteria?', `${earned} min de foco · ${earned} XP · ${earned * 2} Coffee Coins até agora.`, [
      { text: 'Continuar focando', style: 'cancel' }, { text: 'Fechar cafeteria', onPress: finish },
    ]);
  }
  return <>
    <CafeCard stage={state.stage} />
    {active ? <View style={s.panel}>
      <Text style={s.eyebrow}>{last.kind === 'focus' ? 'SESSÃO DE FOCO' : 'PAUSA'}</Text>
      <Text style={s.digits} accessibilityLabel={`Tempo restante: ${clock(last.deadline - now)}`}>{clock(last.deadline - now)}</Text>
      <View style={s.track}><View style={[s.fill, { width: `${Math.min(100, Math.max(0, (now - last.started) * 100 / (last.deadline - last.started)))}%` }]} /></View>
      {last.kind === 'focus' && <>
        {(choices.silence || status.silenceActive) &&
          <Text style={s.copy}>{status.silenceActive ? 'Regra de silêncio ligada' : 'Silêncio indisponível nesta sessão'}</Text>}
        {(choices.pin || status.pinActive || status.kioskActive) &&
          <Text style={s.copy}>{status.kioskActive ? 'Modo quiosque ativo'
            : status.pinActive ? 'Cafeteria fixada' : 'Cafeteria sem fixação'}</Text>}
      </>}
      <Action onPress={stop} secondary>{last.kind === 'focus' ? 'Fechar cafeteria' : 'Encerrar pausa'}</Action>
    </View> : <>
      {last?.kind === 'focus' && <View style={s.receipt}>
        <Text style={s.eyebrow}>{last.ended >= last.deadline ? 'SESSÃO CONCLUÍDA' : 'SESSÃO ENCERRADA'}</Text>
        <Text style={s.heading}>{last.xp} min de foco</Text>
        <Text style={s.copy}>+{last.xp} XP   ·   +{last.xp * 2} Coffee Coins</Text>
        <Action secondary onPress={() => apply(() => game.start('break', 5, Date.now()))}>Fazer pausa de 5 min</Action>
      </View>}
      <View style={s.panel}>
        <Text style={s.heading}>Tempo de foco</Text>
        <View style={s.chips}>{PRESETS.map(p => <Pressable key={p.minutes}
          accessibilityRole="radio" accessibilityLabel={`${p.name}, ${p.minutes} minutos`}
          accessibilityState={{ checked: minutes === p.minutes }} onPress={() => setMinutes(p.minutes)}
          style={[s.chip, minutes === p.minutes && s.selected]}>
          <Text style={[s.chipText, minutes === p.minutes && s.selectedText]}>{p.minutes} min</Text>
        </Pressable>)}</View>
        <Text style={s.copy}>{PRESETS.find(p => p.minutes === minutes).name}   ·   {minutes} XP   ·   {minutes * 2} moedas</Text>
        <ProtectionOptions {...{ status, choices, setChoices }} />
        <Action onPress={() => startFocus(minutes)}>Iniciar sessão de foco</Action>
      </View>
    </>}
  </>;
}

function Shop({ state, game, apply }) {
  return <><Text style={s.heading}>Melhorias da cafeteria</Text>
    {CAFES.slice(1).map((item, index) => {
      const stage = index + 1;
      const owned = state.stage >= stage;
      const locked = stage > state.stage + 1;
      const afford = state.coins >= item.price;
      return <View key={item.name} style={s.shopItem}>
        <CafeCard stage={stage} />
        <Text style={s.copy}>{item.price} Coffee Coins</Text>
        <Action disabled={owned || locked || !afford} onPress={() => apply(() => game.buy(stage))}>
          {owned ? 'Melhoria adquirida' : locked ? 'Requer o café de esquina' : afford ? 'Comprar melhoria' : `Faltam ${item.price - state.coins} moedas`}
        </Action>
      </View>;
    })}
  </>;
}

function History({ history }) {
  const total = history.reduce((sum, row) => sum + row.xp, 0);
  return <>
    <Text style={s.eyebrow}>ÚLTIMOS SETE DIAS</Text>
    <Text style={s.heading}>{total} min de foco</Text>
    {history.length === 0 && <Text style={s.copy}>Suas sessões de foco aparecerão aqui quando terminarem.</Text>}
    {history.map(row => <View key={row.id} style={s.historyRow}>
      <View style={s.historyDetails}>
        <Text style={s.itemName}>{PRESETS.find(p => p.minutes === row.minutes)?.name}</Text>
        <Text style={s.copy}>{new Date(row.ended).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })} · {row.ended >= row.deadline ? 'Concluída' : 'Parcial'}</Text>
      </View>
      <Text style={s.level}>{row.xp} min</Text>
    </View>)}
  </>;
}

function GameScreen({ game }) {
  const [state, setState] = useState(() => game.snapshot(Date.now()));
  const [now, setNow] = useState(Date.now);
  const [tab, setTab] = useState(tabs[0]);
  const [status, setStatus] = useState({});
  const [choices, setChoices] = useState({ silence: false, pin: false });
  const checkProtection = useCallback(result => {
    result?.then(setStatus).catch(() => setStatus({ failed: true }));
  }, []);
  const refresh = useCallback(() => {
    const time = Date.now();
    const next = game.snapshot(time);
    setState(next);
    setNow(time);
    const last = next.last;
    checkProtection(protection?.reconcile(last?.kind === 'focus' && last.ended === null ? last.id : null));
  }, [checkProtection, game]);
  function apply(action) {
    try { action(); refresh(); }
    catch { Alert.alert('Falha ao salvar no aparelho', 'Tente novamente.'); }
  }
  function startFocus(minutes) {
    apply(() => {
      const session = game.start('focus', minutes, Date.now());
      if (session && (choices.silence || choices.pin)) {
        checkProtection(protection?.start(session.id, session.deadline, choices.silence, choices.pin));
      }
    });
  }
  const deadline = state.last?.ended === null ? state.last.deadline : null;
  const pinned = status.pinActive || status.kioskActive;
  useEffect(() => {
    refresh();
    const sub = AppState.addEventListener('change', status => { if (status === 'active') refresh(); });
    return () => sub.remove();
  }, [refresh]);
  useEffect(() => {
    if (deadline === null) return;
    const activeFocusId = state.last.kind === 'focus' ? state.last.id : null;
    let lastChecked = 0;
    const timer = setInterval(() => {
      const time = Date.now();
      if (time >= deadline) refresh();
      else {
        setNow(time);
        if (activeFocusId !== null && time - lastChecked >= 1500) {
          lastChecked = time;
          checkProtection(protection?.reconcile(activeFocusId));
        }
      }
    }, 500);
    return () => clearInterval(timer);
  }, [checkProtection, deadline, refresh, state.last?.id, state.last?.kind]);
  useEffect(() => {
    if (!pinned) return;
    const sub = BackHandler.addEventListener('hardwareBackPress', () => true);
    return () => sub.remove();
  }, [pinned]);
  const visibleTab = pinned ? tabs[0] : tab;

  return <SafeAreaView style={s.screen}>
    <StatusBar barStyle="dark-content" backgroundColor={colors.paper} />
    <View style={s.header}>
      <Image source={require('./assets/icon.png')} style={s.icon} />
      <Text style={s.brand}>Coffee Break</Text>
    </View>
    <View style={s.wallet}>
      <Text style={s.balance}>{state.xp} XP</Text><Text style={s.balance}>{state.coins} Coffee Coins</Text>
    </View>
    <ScrollView key={visibleTab} contentContainerStyle={s.content}>
      {status.cleanupPending && <Text style={s.copy}>Liberação pendente. Confira o Não Perturbe ou a fixação nas configurações do Android.</Text>}
      {status.failed && <Text style={s.copy}>O Android não respondeu à consulta das proteções de foco.</Text>}
      {visibleTab === 'Cafeteria' && <Focus {...{ state, now, apply, game, startFocus, status, choices, setChoices }} />}
      {visibleTab === 'Loja' && <Shop {...{ state, game, apply }} />}
      {visibleTab === 'Histórico' && <History history={state.history} />}
    </ScrollView>
    {!pinned && <View style={s.tabs} accessibilityRole="tablist">
      {tabs.map(label => <Pressable key={label} accessibilityRole="tab" accessibilityState={{ selected: tab === label }}
        style={[s.tab, tab === label && s.activeTab]} onPress={() => { refresh(); setTab(label); }}>
        <Text style={[s.tabText, tab === label && s.activeTabText]}>{label}</Text>
      </Pressable>)}
    </View>}
  </SafeAreaView>;
}

export default function App() {
  const [game] = useState(() => openGame(openDatabaseSync('coffee-break.db')));
  return <SafeAreaProvider><GameScreen game={game} /></SafeAreaProvider>;
}

const s = StyleSheet.create({
  screen: { flex: 1, backgroundColor: colors.paper },
  header: { flexDirection: 'row', alignItems: 'center', gap: 12, paddingHorizontal: 20, paddingTop: 12, paddingBottom: 14 },
  icon: { width: 39, height: 39, borderRadius: 10 },
  brand: { color: colors.green, fontFamily: 'serif', fontSize: 32, fontWeight: 'bold', flexShrink: 1 },
  wallet: { backgroundColor: colors.green, flexDirection: 'row', flexWrap: 'wrap', justifyContent: 'space-between', paddingVertical: 9, paddingHorizontal: 22 },
  balance: { color: '#FFF0D2', fontWeight: '700', fontVariant: ['tabular-nums'] },
  content: { width: '100%', maxWidth: 640, alignSelf: 'center', padding: 20, gap: 18, paddingBottom: 32 },
  card: { overflow: 'hidden', backgroundColor: '#F5EBD2', borderRadius: 12, borderWidth: 1, borderColor: colors.line },
  scene: { width: '100%', aspectRatio: 258 / 112, height: undefined },
  caption: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 6, padding: 13 },
  cafeName: { fontFamily: 'serif', fontWeight: 'bold', color: colors.green, fontSize: 20 },
  level: { color: colors.rust, fontWeight: 'bold', fontSize: 13 },
  panel: { gap: 14 }, receipt: { gap: 10, padding: 16, borderWidth: 1, borderColor: '#BAC7AE', backgroundColor: '#E7EDDF', borderRadius: 12 },
  heading: { fontFamily: 'serif', fontSize: 27, fontWeight: 'bold', color: colors.green },
  eyebrow: { color: colors.muted, fontWeight: 'bold', fontSize: 12, letterSpacing: 1.4 },
  digits: { fontSize: 62, color: colors.green, fontWeight: '600', fontVariant: ['tabular-nums'] },
  chips: { flexDirection: 'row', flexWrap: 'wrap', gap: 8 },
  chip: { minHeight: 44, alignItems: 'center', justifyContent: 'center', paddingHorizontal: 11, borderWidth: 1, borderColor: colors.line, borderRadius: 8 },
  selected: { backgroundColor: colors.green, borderColor: colors.green }, chipText: { color: colors.green, fontWeight: '600' }, selectedText: { color: colors.paper },
  copy: { color: colors.muted, fontSize: 15, lineHeight: 22 },
  options: { gap: 8, borderTopWidth: 1, borderColor: colors.line, paddingTop: 8 },
  option: { flexDirection: 'row', gap: 12, alignItems: 'center', minHeight: 44 },
  optionLabel: { color: colors.green, flex: 1, fontSize: 16 },
  action: { alignItems: 'center', justifyContent: 'center', minHeight: 50, padding: 12, backgroundColor: colors.rust, borderRadius: 9 },
  actionText: { color: '#FFFAF0', textAlign: 'center', fontWeight: 'bold', fontSize: 16 },
  secondary: { borderWidth: 1, borderColor: colors.green, backgroundColor: 'transparent' }, secondaryText: { color: colors.green },
  track: { height: 6, backgroundColor: colors.line, borderRadius: 3, overflow: 'hidden' }, fill: { height: 6, backgroundColor: colors.rust },
  shopItem: { gap: 10 }, historyRow: { flexDirection: 'row', alignItems: 'center', gap: 8, borderBottomWidth: 1, borderColor: colors.line, paddingBottom: 13 },
  historyDetails: { flex: 1 }, itemName: { fontSize: 17, fontWeight: 'bold', color: colors.green },
  tabs: { flexDirection: 'row', borderTopWidth: 1, borderColor: colors.line, paddingVertical: 5, paddingHorizontal: 12, gap: 4 },
  tab: { flex: 1, alignItems: 'center', justifyContent: 'center', minHeight: 46, borderRadius: 8 },
  activeTab: { backgroundColor: '#E1E8D9' }, tabText: { color: colors.muted, fontWeight: '600' }, activeTabText: { color: colors.green },
});
