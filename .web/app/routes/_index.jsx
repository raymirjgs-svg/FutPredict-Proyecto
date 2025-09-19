import {Fragment,useCallback,useContext,useEffect} from "react"
import {EventLoopContext,StateContexts} from "$/utils/context"
import {ReflexEvent,isTrue} from "$/utils/state"
import {Button as RadixThemesButton,Card as RadixThemesCard,Container as RadixThemesContainer,Flex as RadixThemesFlex,Grid as RadixThemesGrid,Heading as RadixThemesHeading,Progress as RadixThemesProgress,Select as RadixThemesSelect,Separator as RadixThemesSeparator,Text as RadixThemesText} from "@radix-ui/themes"
import {Select__group_a182943e1bd53a89827ab24fb8ddd998} from "$/utils/stateful_components"
import {jsx} from "@emotion/react"




function Text_b507167ff8e7f48f927ea6378acd400c () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",color:"blue",size:"5",weight:"bold"},reflex___state____state__fut_predict____fut_predict____state.mensaje_rx_state_)
  )
}


function Progress_91de42be7dca798e21339a05d97d4a3f () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesProgress,{color:"green",css:({ ["width"] : "320px" }),value:reflex___state____state__fut_predict____fut_predict____state.progreso_rx_state_},)
  )
}


function Text_02854305671041e8e7cddb175c072410 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",color:"gray",size:"4"},(reflex___state____state__fut_predict____fut_predict____state.progreso_rx_state_+"%"))
  )
}


function Text_6c8d45bd118dca00673c2c4466ed4e79 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",color:"gray",css:({ ["fontFamily"] : "monospace", ["--default-font-family"] : "monospace" }),size:"2"},reflex___state____state__fut_predict____fut_predict____state.debug_info_rx_state_)
  )
}


function Text_febfda4ee2f21f732a0fa34165ddd3fa () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",color:"gray",size:"4"},reflex___state____state__fut_predict____fut_predict____state.mensaje_rx_state_)
  )
}


function Text_b35bd538e5b955f6cf221198c422e4c8 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",size:"2"},("Ligas: "+reflex___state____state__fut_predict____fut_predict____state.num_ligas_rx_state_))
  )
}


function Text_6b0d46efcd8627a65dcc018569d81d3d () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",size:"2"},("Partidos: "+reflex___state____state__fut_predict____fut_predict____state.num_partidos_rx_state_))
  )
}


function Text_3ca6871e3648d338142ef263a3e493fe () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",size:"2"},("Modelos: "+reflex___state____state__fut_predict____fut_predict____state.num_modelos_rx_state_))
  )
}


function Text_312ab45c39b5ab6070abfa8ca71a9591 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",css:({ ["fontFamily"] : "monospace", ["--default-font-family"] : "monospace" }),size:"2"},reflex___state____state__fut_predict____fut_predict____state.debug_info_rx_state_)
  )
}


function Select__group_6df3da3adda0144625d17768ebd31670 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesSelect.Group,{},"",reflex___state____state__fut_predict____fut_predict____state.ligas_disponibles_rx_state_.map((item_rx_state_,index_a4c056de887ac0859af139cad1744de9)=>(jsx(RadixThemesSelect.Item,{key:index_a4c056de887ac0859af139cad1744de9,value:item_rx_state_},item_rx_state_))))
  )
}


function Select__root_a06442a6f3a7caf2aeb4f0b78ee69d61 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)
const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_change_aaf87213da226ce073442a90c75d4c5d = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.set_liga", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesSelect.Root,{onValueChange:on_change_aaf87213da226ce073442a90c75d4c5d,value:reflex___state____state__fut_predict____fut_predict____state.liga_seleccionada_rx_state_},jsx(RadixThemesSelect.Trigger,{placeholder:"Elige una liga"},),jsx(RadixThemesSelect.Content,{},jsx(Select__group_6df3da3adda0144625d17768ebd31670,{},)))
  )
}


function Text_cfcddfc018509552a4fdf959acd84db6 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesText,{as:"p",color:"gray",size:"2"},("Equipos disponibles: "+reflex___state____state__fut_predict____fut_predict____state.equipos_disponibles_rx_state_.length))
  )
}


function Select__root_d9338c5f649266a0153e90e22456cd6c () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)
const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_change_289f0a95d442bdb11799b14e0e057909 = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.set_local", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesSelect.Root,{onValueChange:on_change_289f0a95d442bdb11799b14e0e057909,value:reflex___state____state__fut_predict____fut_predict____state.equipo_local_rx_state_},jsx(RadixThemesSelect.Trigger,{placeholder:"Local"},),jsx(RadixThemesSelect.Content,{},jsx(Select__group_a182943e1bd53a89827ab24fb8ddd998,{},)))
  )
}


function Select__root_5df0c5176eefffc9b72fde6a2fd7645d () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)
const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_change_2cd7b0a3e6e4f4b25834ee6efebf0d56 = useCallback(((_ev_0) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.set_visitante", ({ ["value"] : _ev_0 }), ({  })))], [_ev_0], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesSelect.Root,{onValueChange:on_change_2cd7b0a3e6e4f4b25834ee6efebf0d56,value:reflex___state____state__fut_predict____fut_predict____state.equipo_visitante_rx_state_},jsx(RadixThemesSelect.Trigger,{placeholder:"Visitante"},),jsx(RadixThemesSelect.Content,{},jsx(Select__group_a182943e1bd53a89827ab24fb8ddd998,{},)))
  )
}


function Button_25436dc61549e5e92744be94d356a3ec () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_a9a69ee44fde704e7057154fb42b35d1 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.predecir_partido", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{color:"blue",onClick:on_click_a9a69ee44fde704e7057154fb42b35d1},"\ud83c\udfaf Predecir")
  )
}


function Button_4f4ed15633911036f9f9c67052ad71d4 () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_fb70e83834871f78d9b9b4a41449cef2 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.iniciar_compuesto", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{color:"green",onClick:on_click_fb70e83834871f78d9b9b4a41449cef2},"\ud83d\ude80 Descargar Datos")
  )
}


function Button_e4184f590dff3b1171ba47772d63f473 () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_654e1a93a80b85c2de285d9d0bcdc253 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.usar_ejemplo", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{color:"purple",onClick:on_click_654e1a93a80b85c2de285d9d0bcdc253},"\ud83e\uddea Usar Ejemplo")
  )
}


function Grid_b071086a3b315d0b568ca83154ee1514 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesGrid,{columns:"3",gap:"4"},reflex___state____state__fut_predict____fut_predict____state.lista_predicciones_rx_state_.map((stat_rx_state_,index_f30f2baf66636ebc6c68cded92f716f3)=>(jsx(RadixThemesCard,{css:({ ["padding"] : "1em", ["width"] : "100%" }),key:index_f30f2baf66636ebc6c68cded92f716f3},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"3"},jsx(RadixThemesHeading,{size:"4"},stat_rx_state_),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"row",gap:"6"},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"3"},jsx(RadixThemesText,{as:"p",color:"green"},"LOCAL"),jsx(RadixThemesText,{as:"p",size:"4"},reflex___state____state__fut_predict____fut_predict____state.predicciones_rx_state_[stat_rx_state_]["local"])),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"3"},jsx(RadixThemesText,{as:"p",color:"blue"},"PRED"),jsx(RadixThemesText,{as:"p",size:"5"},reflex___state____state__fut_predict____fut_predict____state.predicciones_rx_state_[stat_rx_state_]["prediccion"])),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"3"},jsx(RadixThemesText,{as:"p",color:"red"},"VISIT"),jsx(RadixThemesText,{as:"p",size:"4"},reflex___state____state__fut_predict____fut_predict____state.predicciones_rx_state_[stat_rx_state_]["visitante"]))),jsx(RadixThemesSeparator,{size:"4"},),jsx(RadixThemesText,{as:"p",color:"gray",size:"2"},("Precisi\u00f3n: "+reflex___state____state__fut_predict____fut_predict____state.predicciones_rx_state_[stat_rx_state_]["precision"]+"%")))))))
  )
}


function Fragment_08ddc96441a6fa5e02a58a0b086a6834 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(Fragment,{},(isTrue(reflex___state____state__fut_predict____fut_predict____state.lista_predicciones_rx_state_)?(jsx(Fragment,{},jsx(Grid_b071086a3b315d0b568ca83154ee1514,{},))):(jsx(Fragment,{},jsx(RadixThemesText,{as:"p",color:"gray"},"A\u00fan no hay predicciones.")))))
  )
}


function Button_dcc2c521f954e4a88d042ab26a774206 () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_fb70e83834871f78d9b9b4a41449cef2 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.iniciar_compuesto", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{color:"green",onClick:on_click_fb70e83834871f78d9b9b4a41449cef2,size:"4"},"\ud83d\ude80 Descargar Datos Reales")
  )
}


function Button_4e7884ff0b9d63cd7bf5d458c9e2016c () {
  const [addEvents, connectErrors] = useContext(EventLoopContext);

const on_click_654e1a93a80b85c2de285d9d0bcdc253 = useCallback(((_e) => (addEvents([(ReflexEvent("reflex___state____state.fut_predict____fut_predict____state.usar_ejemplo", ({  }), ({  })))], [_e], ({  })))), [addEvents, ReflexEvent])

  return (
    jsx(RadixThemesButton,{color:"purple",onClick:on_click_654e1a93a80b85c2de285d9d0bcdc253,size:"4"},"\ud83e\uddea Usar Datos de Ejemplo")
  )
}


function Fragment_6be699be3ddc0acd6f55343d28fab2e7 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(Fragment,{},(reflex___state____state__fut_predict____fut_predict____state.datos_cargados_rx_state_?(jsx(Fragment,{},jsx(RadixThemesContainer,{css:({ ["padding"] : "2em", ["maxWidth"] : "1200px", ["width"] : "100%" }),size:"3"},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"6"},jsx(RadixThemesHeading,{color:"blue",size:"8"},"\ud83e\udd16 FutPredict Pro"),jsx(Text_febfda4ee2f21f732a0fa34165ddd3fa,{},),jsx(RadixThemesCard,{css:({ ["padding"] : "1em" })},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"2"},jsx(RadixThemesHeading,{size:"4"},"\ud83d\udd27 Debug Info"),jsx(Text_b35bd538e5b955f6cf221198c422e4c8,{},),jsx(Text_6b0d46efcd8627a65dcc018569d81d3d,{},),jsx(Text_3ca6871e3648d338142ef263a3e493fe,{},),jsx(Text_312ab45c39b5ab6070abfa8ca71a9591,{},))),jsx(RadixThemesSeparator,{size:"4"},),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"row",gap:"8"},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"2"},jsx(RadixThemesHeading,{size:"5"},"\u26bd Seleccionar Liga"),jsx(Select__root_a06442a6f3a7caf2aeb4f0b78ee69d61,{},),jsx(Text_cfcddfc018509552a4fdf959acd84db6,{},)),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"row",gap:"4"},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"2"},jsx(RadixThemesText,{as:"p",css:({ ["fontWeight"] : "bold" })},"Equipo Local"),jsx(Select__root_d9338c5f649266a0153e90e22456cd6c,{},)),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"2"},jsx(RadixThemesText,{as:"p",css:({ ["fontWeight"] : "bold" })},"Equipo Visitante"),jsx(Select__root_5df0c5176eefffc9b72fde6a2fd7645d,{},)))),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"row",gap:"4"},jsx(Button_25436dc61549e5e92744be94d356a3ec,{},),jsx(Button_4f4ed15633911036f9f9c67052ad71d4,{},),jsx(Button_e4184f590dff3b1171ba47772d63f473,{},)),jsx(RadixThemesSeparator,{size:"4"},),jsx(Fragment_08ddc96441a6fa5e02a58a0b086a6834,{},))))):(jsx(Fragment,{},jsx(RadixThemesFlex,{css:({ ["display"] : "flex", ["alignItems"] : "center", ["justifyContent"] : "center", ["height"] : "85vh" })},jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"column",gap:"4"},jsx(RadixThemesHeading,{color:"blue",size:"8"},"\ud83e\udd16 FutPredict Pro"),jsx(RadixThemesText,{as:"p",color:"gray"},"Elige una opci\u00f3n para comenzar:"),jsx(RadixThemesFlex,{align:"start",className:"rx-Stack",direction:"row",gap:"4"},jsx(Button_dcc2c521f954e4a88d042ab26a774206,{},),jsx(Button_4e7884ff0b9d63cd7bf5d458c9e2016c,{},)),jsx(RadixThemesText,{as:"p",color:"gray",size:"2"},"Los datos de ejemplo son m\u00e1s r\u00e1pidos para probar")))))))
  )
}


function Fragment_7f01a046a58d9b40250a33e1db536c23 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(Fragment,{},(reflex___state____state__fut_predict____fut_predict____state.loading_rx_state_?(jsx(Fragment,{},jsx(RadixThemesFlex,{css:({ ["display"] : "flex", ["alignItems"] : "center", ["justifyContent"] : "center", ["height"] : "90vh" })},jsx(RadixThemesFlex,{align:"center",className:"rx-Stack",direction:"column",gap:"4"},jsx(RadixThemesText,{as:"p",css:({ ["animation"] : "spin 2s linear infinite", ["fontSize"] : "4em", ["margin"] : "1em" })},"\u26bd"),jsx(Text_b507167ff8e7f48f927ea6378acd400c,{},),jsx(Progress_91de42be7dca798e21339a05d97d4a3f,{},),jsx(Text_02854305671041e8e7cddb175c072410,{},),jsx(Text_6c8d45bd118dca00673c2c4466ed4e79,{},),jsx(RadixThemesText,{as:"p",color:"orange",size:"2"},"Proceso con timeouts para evitar colgarse"))))):(jsx(Fragment_6be699be3ddc0acd6f55343d28fab2e7,{},))))
  )
}


export default function Component() {





  return (
    jsx(Fragment,{},jsx(Fragment_7f01a046a58d9b40250a33e1db536c23,{},),jsx("title",{},"Futpredict | Index"),jsx("meta",{content:"favicon.ico",property:"og:image"},))
  )
}